#include <iostream>
#include <regex>
#include <string>

bool email_ok(const std::string& email) {
    const std::regex pattern(
        R"([A-Za-z0-9_%+-]+(\.[A-Za-z0-9_%+-]+)*@([A-Za-z0-9]([A-Za-z0-9-]*[A-Za-z0-9])?\.)+[A-Za-z]{2,})");
    return std::regex_match(email, pattern);
}

bool age_ok(const std::string& age) {
    std::regex age_pattern(R"([0-9]{1,3})");

    if (!std::regex_match(age, age_pattern)) {
        return false;
    }

    int age_number = std::stoi(age);
    return age_number >= 1 && age_number <= 120;
}

int main() {
    std::string email;
    std::string age;

    std::cout << "Email: ";
    std::getline(std::cin, email);

    std::cout << "Age: ";
    std::getline(std::cin, age);

    std::cout << "Email valid? " << (email_ok(email) ? "YES" : "NO") << '\n';
    std::cout << "Age valid? " << (age_ok(age) ? "YES" : "NO") << '\n';

    return 0;
}
