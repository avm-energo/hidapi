cmake_minimum_required(VERSION 3.25)

project(avm-hidapi
    VERSION 1.0.0
    LANGUAGES C
    HOMEPAGE_URL "https://git.avmenergo.ru/avm-energo/hidapi.git"
    DESCRIPTION "A USB HID application library for AVM-Energo C++ projects"
)
set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(SYSTEM_NAME STREQUAL "linux")
    option(HIDAPI_WITH_HIDRAW "Build HIDRAW-based implementation of HIDAPI" ON)
    option(HIDAPI_WITH_LIBUSB "Build LIBUSB-based implementation of HIDAPI" OFF)
endif()

list(APPEND CMAKE_MODULE_PATH ${CMAKE_CURRENT_SOURCE_DIR}/cmake)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

if(MSVC)
  add_compile_definitions(_CRT_SECURE_NO_WARNINGS)
  add_compile_definitions(_CRT_NONSTDC_NO_DEPRECATE)
endif(MSVC)

# The library

include(GNUInstallDirs)

set(public_headers "${CMAKE_SOURCE_DIR}/hidapi/hidapi.h")

add_library(avm-hidapi_include INTERFACE)

target_include_directories(avm-hidapi_include INTERFACE
    "${CMAKE_SOURCE_DIR}/hidapi"
)
add_library(avm-energo::avm-hidapi_include ALIAS avm-hidapi_include)

install(TARGETS avm-hidapi_include EXPORT ${PROJECT_NAME})

# Using compile warnings to detect bugs and mistakes
if(SYSTEM_NAME STREQUAL "windows")
    target_include_directories(avm-hidapi_include INTERFACE
        "$<BUILD_INTERFACE:${CMAKE_SOURCE_DIR}/windows>"
    )
    target_compile_options(${PROJECT_NAME} PRIVATE)
else() # # GCC or Clang
    add_subdirectory(linux)
    if(NOT BUILD_SHARED_LIBS)
        set(HIDAPI_NEED_EXPORT_THREADS TRUE)
        set(HIDAPI_NEED_EXPORT_LIBUDEV TRUE)
    endif()
    target_include_directories(avm-hidapi_include INTERFACE
        "$<BUILD_INTERFACE:${CMAKE_SOURCE_DIR}/libusb>"
    )
    add_subdirectory(libusb)
    if(NOT BUILD_SHARED_LIBS)
        set(HIDAPI_NEED_EXPORT_THREADS TRUE)
        if(NOT TARGET usb-1.0)
            set(HIDAPI_NEED_EXPORT_LIBUSB TRUE)
        endif()
    endif()
endif()

# --- Install libs and binaries ---
set(PROJECT_INSTALL_CMAKEDIR "${CMAKE_INSTALL_LIBDIR}/cmake/${PROJECT_NAME}"
    CACHE STRING "Path to ${PROJECT_NAME} CMake files")

set(VERSION_IN ${CMAKE_CURRENT_SOURCE_DIR}/VERSION.in)
set(VERSION_OUT ${CMAKE_CURRENT_SOURCE_DIR}/package/src/VERSION)
configure_file(${VERSION_IN} ${VERSION_OUT} @ONLY)
