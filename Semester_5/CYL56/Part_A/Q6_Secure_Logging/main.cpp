#include <ctime>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <stdexcept>
#include <string>

class Logger {
    std::ofstream file;
public:
    explicit Logger(const std::string& name) : file(name, std::ios::app) {
        if (!file) throw std::runtime_error("cannot open log");
    }
    void log(const std::string& level, const std::string& message) {
        if (message.find_first_not_of(" \t\r\n") == std::string::npos) throw std::invalid_argument("blank message");
        std::time_t now = std::time(nullptr);
        file << std::put_time(std::localtime(&now), "%d-%m-%Y %H:%M:%S")
             << " [" << level << "] " << message << '\n';
        std::cout << std::put_time(std::localtime(&now), "%d-%m-%Y %H:%M:%S")
                  << " [" << level << "] " << message << '\n';
        file.flush();
        if (!file) throw std::runtime_error("log write failed");
    }
};

int main() {
    Logger log("app.log");
    log.log("INFO", "Started");
    log.log("WARNING", "Failed login");
    log.log("ERROR", "Example error");
    for (const auto& message : {"", " \t"}) {
        try { log.log("INFO", message); }
        catch (const std::invalid_argument& e) { std::cout << "Rejected: " << e.what() << '\n'; }
    }
    std::cout << "Wrote three log entries.\n";
}
