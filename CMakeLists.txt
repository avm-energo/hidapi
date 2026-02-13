cmake_minimum_required(VERSION 3.25)

project(avm-hidapi LANGUAGES C
    VERSION 1.0.0
    LANGUAGES C
    HOMEPAGE_URL "https://git.avmenergo.ru/avm-energo/hidapi.git"
    DESCRIPTION "A USB HID application library for AVM-Energo C++ projects"
)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

list(APPEND CMAKE_MODULE_PATH ${CMAKE_CURRENT_SOURCE_DIR}/cmake)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

if(MSVC)
  add_compile_definitions(_CRT_SECURE_NO_WARNINGS)
  add_compile_definitions(_CRT_NONSTDC_NO_DEPRECATE)
endif(MSVC)

# The library

include(GNUInstallDirs)

# Library building settings
if(BUILD_SHARED_LIBS)
    message(STATUS "${PROJECT_NAME} ${PROJECT_VERSION} SHARED LIBRARY")
    add_library(${PROJECT_NAME} SHARED ${h_sources} ${cpp_sources})
    target_compile_definitions(${PROJECT_NAME} PRIVATE -DAVM_EXPORTS)
    target_compile_definitions(${PROJECT_NAME} INTERFACE -DAVM_IMPORTS)
else()
    message(STATUS "${PROJECT_NAME} STATIC LIBRARY")
    add_library(${PROJECT_NAME} STATIC ${h_sources} ${cpp_sources})
    target_compile_definitions(${PROJECT_NAME} PUBLIC -DHAVE_STATIC_BUILD)
endif()

add_library(avm-energo::${PROJECT_NAME} ALIAS ${PROJECT_NAME})

set(public_headers "${CMAKE_CURRENT_SOURCE_DIR}/hidapi/hidapi.h")

# Set project version as target property
set_target_properties(${PROJECT_NAME} PROPERTIES
  VERSION ${PROJECT_VERSION}
  SOVERSION ${PROJECT_VERSION_MAJOR}
  PUBLIC_HEADER "${public_headers}""
)

# Using compile warnings to detect bugs and mistakes
if(SYSTEM_NAME STREQUAL "windows")
  target_compile_options(${PROJECT_NAME} PRIVATE)
else() # # GCC or Clang
  target_compile_options(${PROJECT_NAME} PRIVATE -Wall -Wextra -Wpedantic -Wno-nullability-extension)
endif()

target_link_libraries(
    ${PROJECT_NAME} PUBLIC
)

target_include_directories(${PROJECT_NAME} PUBLIC
  "$<BUILD_INTERFACE:${CMAKE_CURRENT_SOURCE_DIR}>"
  "$<INSTALL_INTERFACE:${CMAKE_INSTALL_INCLUDEDIR}>")

# --- Install libs and binaries ---
set(PROJECT_INSTALL_CMAKEDIR "${CMAKE_INSTALL_LIBDIR}/cmake/${PROJECT_NAME}"
    CACHE STRING "Path to ${PROJECT_NAME} CMake files")

install(TARGETS ${PROJECT_NAME}
        EXPORT ${PROJECT_NAME}_Targets
        ARCHIVE DESTINATION ${CMAKE_INSTALL_LIBDIR}
        LIBRARY DESTINATION ${CMAKE_INSTALL_LIBDIR}
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
        PUBLIC_HEADER DESTINATION ${CMAKE_INSTALL_INCLUDEDIR}
    )

if(WIN32)
    add_subdirectory("${CMAKE_CURRENT_SOURCE_DIR}/windows" windows)
else()
    add_subdirectory("${CMAKE_CURRENT_SOURCE_DIR}/linux" linux)
endif()

include(CMakePackageConfigHelpers)

# create version file for cmake project
write_basic_package_version_file(${PROJECT_NAME}ConfigVersion.cmake
    VERSION ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion)

configure_package_config_file(
    "${CMAKE_CURRENT_SOURCE_DIR}/cmake/in/${PROJECT_NAME}Config.cmake.in"
    "${PROJECT_BINARY_DIR}/${PROJECT_NAME}Config.cmake"
    INSTALL_DESTINATION
    ${PROJECT_INSTALL_CMAKEDIR})

install(EXPORT ${PROJECT_NAME}_Targets
        FILE ${PROJECT_NAME}Targets.cmake
        NAMESPACE ${PROJECT_NAME}::
        DESTINATION ${PROJECT_INSTALL_CMAKEDIR})

install(FILES "${PROJECT_BINARY_DIR}/${PROJECT_NAME}Config.cmake"
        "${PROJECT_BINARY_DIR}/${PROJECT_NAME}ConfigVersion.cmake"
        DESTINATION ${PROJECT_INSTALL_CMAKEDIR})

set(VERSION_IN ${CMAKE_CURRENT_SOURCE_DIR}/VERSION.in)
set(VERSION_OUT ${CMAKE_CURRENT_SOURCE_DIR}/package/src/VERSION)
configure_file(${VERSION_IN} ${VERSION_OUT} @ONLY)
