// Problem: Hello World (greeting program)
// Build:   g++ -std=c++20 -O2 -Wall -Wextra -pedantic solution.cpp -o solution
#include <iostream>
#include <string>

namespace {

// Remove spaces, tabs and carriage returns from both ends of the text.
// Returns an empty string when the text has nothing else in it.
std::string trim(const std::string& text) {
    const auto first = text.find_first_not_of(" \t\r");
    if (first == std::string::npos) {
        return "";
    }
    const auto last = text.find_last_not_of(" \t\r");
    return text.substr(first, last - first + 1);
}

// Build the greeting. An empty name falls back to "World".
std::string buildGreeting(const std::string& rawName) {
    const std::string name = trim(rawName);
    const std::string target = name.empty() ? "World" : name;
    return "Hello, " + target + "!";
}

}  // namespace

int main() {
    std::string line;
    // If the input is empty, getline fails and leaves `line` empty.
    // That is fine: the program then greets the whole world.
    std::getline(std::cin, line);
    std::cout << buildGreeting(line) << '\n';
    return 0;
}
