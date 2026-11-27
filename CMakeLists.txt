cmake_minimum_required(VERSION 3.20)
project(open_cpp LANGUAGES CXX)

# Default learning standard is C++20. A problem can ask for another standard
# with a header comment in solution.cpp, for example:  // open-cpp: std=c++23
set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_CXX_EXTENSIONS OFF)

if(NOT CMAKE_BUILD_TYPE)
  set(CMAKE_BUILD_TYPE Release)
endif()

option(OPEN_CPP_SANITIZE "Build with AddressSanitizer and UBSan" OFF)

find_package(Python3 REQUIRED COMPONENTS Interpreter)
enable_testing()

# Every solution.cpp becomes one executable and one CTest test.
# The test runs scripts/run_tests.py, which feeds it the cases in test_cases.md.
file(GLOB_RECURSE OPEN_CPP_SOLUTIONS
     RELATIVE "${CMAKE_SOURCE_DIR}"
     CONFIGURE_DEPENDS
     "[0-9][0-9]-*/*/solution.cpp")

foreach(solution IN LISTS OPEN_CPP_SOLUTIONS)
  get_filename_component(problem_dir "${solution}" DIRECTORY)
  string(REPLACE "/" "_" target_name "${problem_dir}")

  add_executable(${target_name} "${solution}")
  target_compile_options(${target_name} PRIVATE
    -Wall -Wextra -pedantic -Werror -DOPEN_CPP_CROSSCHECK)
  set_target_properties(${target_name} PROPERTIES
    RUNTIME_OUTPUT_DIRECTORY "${CMAKE_BINARY_DIR}/bin")

  file(STRINGS "${solution}" header_lines LIMIT_COUNT 8)
  foreach(line IN LISTS header_lines)
    if(line MATCHES "open-cpp: *std=c\\+\\+([0-9][0-9])")
      set_property(TARGET ${target_name} PROPERTY CXX_STANDARD ${CMAKE_MATCH_1})
    endif()
  endforeach()

  if(OPEN_CPP_SANITIZE)
    target_compile_options(${target_name} PRIVATE
      -O1 -g -fsanitize=address,undefined -fno-sanitize-recover=undefined)
    target_link_options(${target_name} PRIVATE -fsanitize=address,undefined)
  endif()

  add_test(NAME ${target_name}
    COMMAND ${Python3_EXECUTABLE} "${CMAKE_SOURCE_DIR}/scripts/run_tests.py"
            --problem "${CMAKE_SOURCE_DIR}/${problem_dir}"
            --binary "$<TARGET_FILE:${target_name}>")
endforeach()

# One extra test: documentation structure audit.
add_test(NAME structure_audit
  COMMAND ${Python3_EXECUTABLE} "${CMAKE_SOURCE_DIR}/scripts/validate_structure.py")

list(LENGTH OPEN_CPP_SOLUTIONS OPEN_CPP_COUNT)
message(STATUS "open-cpp: found ${OPEN_CPP_COUNT} problems")
