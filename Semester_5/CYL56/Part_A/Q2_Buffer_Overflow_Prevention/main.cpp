#include <cstring>
#include <iostream>
#include <stdexcept>
#include <string>

class SafeBuffer {
    char data[64]{};
    std::size_t length = 0;
public:
    void store(const std::string& text) {
        if (text.size() >= sizeof(data))
            throw std::overflow_error("Buffer overflow prevented: input too large");
        std::memcpy(data, text.c_str(), text.size() + 1);
        length = text.size();
    }
    const char* get() const { return data; }
    std::size_t size() const { return length; }
    void clear() { std::memset(data, 0, sizeof(data)); length = 0; }
};

int main() {
    SafeBuffer buffer;
    buffer.store("Hello, Secure World!");
    std::cout << "Stored: " << buffer.get() << "\nSize: " << buffer.size() << '\n';
    buffer.clear();
    std::cout << "Size after clear: " << buffer.size() << '\n';
    try { buffer.store(std::string(100, 'A')); }
    catch (const std::overflow_error& e) { std::cout << "Caught: " << e.what() << '\n'; }
}
