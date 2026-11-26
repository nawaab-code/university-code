#include <iostream>
#include <limits>
#include <stdexcept>

int safe_add(int a, int b) {
    const int max = std::numeric_limits<int>::max();
    const int min = std::numeric_limits<int>::min();
    if ((b > 0 && a > max - b) || (b < 0 && a < min - b)) {
        throw std::overflow_error("addition overflows int");
    }
    return a + b;
}

int safe_multiply(int a, int b) {
    const int max = std::numeric_limits<int>::max();
    const int min = std::numeric_limits<int>::min();
    if (a > 0) {
        if ((b > 0 && a > max / b) || (b < 0 && b < min / a))
            throw std::overflow_error("multiplication overflows int");
    } else if (a < 0) {
        if ((b > 0 && a < min / b) || (b < 0 && a < max / b))
            throw std::overflow_error("multiplication overflows int");
    }
    return a * b;
}

int safe_subtract(int a, int b) {
    const int max = std::numeric_limits<int>::max();
    const int min = std::numeric_limits<int>::min();
    if ((b > 0 && a < min + b) || (b < 0 && a > max + b))
        throw std::overflow_error("subtraction overflows int");
    return a - b;
}

int safe_divide(int a, int b) {
    if (b == 0) throw std::invalid_argument("division by zero");
    if (a == std::numeric_limits<int>::min() && b == -1)
        throw std::overflow_error("division overflows int");
    return a / b;
}

int main() {
    int choice, a, b;
    while (std::cout << "1 Add  2 Subtract  3 Multiply  4 Divide  0 Exit\nChoice: "
           && std::cin >> choice && choice != 0) {
        if (choice < 1 || choice > 4) {
            std::cout << "Invalid choice\n";
            continue;
        }
        std::cout << "Two integers: ";
        if (!(std::cin >> a >> b)) { std::cerr << "Invalid integers\n"; return 1; }
        try {
            int result = choice == 1 ? safe_add(a, b) : choice == 2 ? safe_subtract(a, b)
                       : choice == 3 ? safe_multiply(a, b) : safe_divide(a, b);
            std::cout << "Result: " << result << '\n';
        } catch (const std::exception& e) { std::cout << "Rejected: " << e.what() << '\n'; }
    }
    if (!std::cin) { std::cerr << "Invalid choice\n"; return 1; }
}
