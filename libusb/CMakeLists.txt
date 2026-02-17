cmake_minimum_required(VERSION 3.6.3...3.25 FATAL_ERROR)

set(SUBPROJECT_NAME "avm-hidapi-libusb")

list(APPEND public_headers "hidapi_libusb.h")

# Library building settings
if(BUILD_SHARED_LIBS)
    message(STATUS "${SUBPROJECT_NAME} ${PROJECT_VERSION} SHARED LIBRARY")
    add_library(${SUBPROJECT_NAME} SHARED ${public_headers} hid.c)
    target_compile_definitions(${SUBPROJECT_NAME} PRIVATE -DAVM_EXPORTS)
    target_compile_definitions(${SUBPROJECT_NAME} INTERFACE -DAVM_IMPORTS)
else()
    message(STATUS "${SUBPROJECT_NAME} STATIC LIBRARY")
    add_library(${SUBPROJECT_NAME} STATIC ${public_headers} hid.c)
    target_compile_definitions(${SUBPROJECT_NAME} PUBLIC -DHAVE_STATIC_BUILD)
endif()

if(SYSTEM_NAME STREQUAL "windows")
    target_compile_options(${SUBPROJECT_NAME} PRIVATE)
    add_compile_definitions(SYSTEM_TYPE=1)
else()
    target_compile_options(${SUBPROJECT_NAME} PRIVATE -Wall -Wextra -Wpedantic -Wno-nullability-extension)
    add_compile_definitions(SYSTEM_TYPE=0)
endif()

target_link_libraries(${SUBPROJECT_NAME} PRIVATE avm-hidapi_include)

if(TARGET usb-1.0)
    target_link_libraries(${SUBPROJECT_NAME} PRIVATE usb-1.0)
else()
    include(FindPkgConfig)
    pkg_check_modules(libusb REQUIRED IMPORTED_TARGET libusb-1.0>=1.0.9)
    target_link_libraries(${SUBPROJECT_NAME} PRIVATE PkgConfig::libusb)
endif()

find_package(Threads REQUIRED)

target_link_libraries(${SUBPROJECT_NAME} PRIVATE Threads::Threads)

target_compile_definitions(${SUBPROJECT_NAME} PRIVATE NO_ICONV)

# Set project version as target property
set_target_properties(${SUBPROJECT_NAME} PROPERTIES
    EXPORT_NAME "avm-libusb"
    OUTPUT_NAME "${SUBPROJECT_NAME}"
    VERSION ${PROJECT_VERSION}
    SOVERSION ${PROJECT_VERSION_MAJOR}
    PUBLIC_HEADER "${public_headers}"
)

# compatibility with find_package()
add_library(avm-energo::libusb ALIAS ${SUBPROJECT_NAME})

set(PROJECT_INSTALL_CMAKEDIR "${CMAKE_INSTALL_LIBDIR}/cmake/${PROJECT_NAME}")

include(CMakePackageConfigHelpers)

# create version file for cmake project
write_basic_package_version_file(${SUBPROJECT_NAME}ConfigVersion.cmake
    VERSION ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion)

configure_package_config_file(
    "${CMAKE_SOURCE_DIR}/cmake/in/${SUBPROJECT_NAME}Config.cmake.in"
    "${PROJECT_BINARY_DIR}/${SUBPROJECT_NAME}Config.cmake"
    INSTALL_DESTINATION ${PROJECT_INSTALL_CMAKEDIR}
)

install(FILES "${PROJECT_BINARY_DIR}/${SUBPROJECT_NAME}Config.cmake"
        "${PROJECT_BINARY_DIR}/${SUBPROJECT_NAME}ConfigVersion.cmake"
        DESTINATION ${PROJECT_INSTALL_CMAKEDIR})

install(TARGETS ${SUBPROJECT_NAME} EXPORT ${SUBPROJECT_NAME}_Targets
    LIBRARY DESTINATION "${CMAKE_INSTALL_LIBDIR}"
    ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}"
    RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    PUBLIC_HEADER DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}/avm-hidapi"
)

install(EXPORT ${SUBPROJECT_NAME}_Targets
    FILE ${SUBPROJECT_NAME}Targets.cmake
    NAMESPACE avm-energo::
    DESTINATION ${PROJECT_INSTALL_CMAKEDIR}
)
