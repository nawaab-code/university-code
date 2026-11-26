#include <iostream>
#include <memory>
#include <stdexcept>

class IntegerArray {
    std::size_t size;
    std::unique_ptr<int[]> data;
public:
    explicit IntegerArray(std::size_t n) : size(n), data(std::make_unique<int[]>(n)) {
        std::cout << "Allocated " << n << " integers\n";
    }
    int& at(std::size_t i) {
        if (i >= size) throw std::out_of_range("invalid index");
        return data[i];
    }
    void display() const {
        for (std::size_t i = 0; i < size; ++i) std::cout << data[i] << ' ';
        std::cout << '\n';
    }
    long long sum() const {
        long long total = 0;
        for (std::size_t i = 0; i < size; ++i) total += data[i];
        return total;
    }
    void clear() { data.reset(); size = 0; }
};

int main() {
    {
        IntegerArray numbers(5);
        for (int i = 0; i < 5; ++i) numbers.at(i) = i * 10;
        std::cout << "Values: ";
        numbers.display();
        std::cout << "Sum: " << numbers.sum() << '\n';
        try { numbers.at(10) = 99; }
        catch (const std::out_of_range& e) { std::cout << "Caught: " << e.what() << '\n'; }
    }
    std::cout << "Scope ended; array released automatically.\n";
    IntegerArray other(2);
    other.clear();
    std::cout << "Sum after clear: " << other.sum() << '\n';
    try { other.at(0) = 1; }
    catch (const std::out_of_range& e) { std::cout << "Caught after clear: " << e.what() << '\n'; }
}
