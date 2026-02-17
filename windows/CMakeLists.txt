set(SUBPROJECT_NAME "avm-hidapi-windows")

list(APPEND public_headers "${SUBPROJECT_NAME}.h")

set(SOURCES
    hid.c
    hidapi_cfgmgr32.h
    hidapi_descriptor_reconstruct.c
    hidapi_descriptor_reconstruct.h
    hidapi_hidclass.h
    hidapi_hidpi.h
    hidapi_hidsdi.h
)

if(BUILD_SHARED_LIBS)
    list(APPEND SOURCES hidapi.rc)
endif()

add_library(${SUBPROJECT_NAME}
    ${public_headers}
    ${SOURCES}
)

target_link_libraries(${SUBPROJECT_NAME} PRIVATE avm-hidapi_include)


set_target_properties(${SUBPROJECT_NAME}
    PROPERTIES
        EXPORT_NAME "winapi"
        OUTPUT_NAME "${SUBPROJECT_NAME}"
        VERSION ${PROJECT_VERSION}
        PUBLIC_HEADER "${public_headers}"
)

# compatibility with find_package()
add_library(avm-energo::winapi ALIAS ${SUBPROJECT_NAME})
# # compatibility with raw library link
# add_library(hidapi ALIAS ${SUBPROJECT_NAME})

install(TARGETS ${SUBPROJECT_NAME} EXPORT ${SUBPROJECT_NAME}_Targets
    RUNTIME DESTINATION "${CMAKE_INSTALL_BINDIR}"
    LIBRARY DESTINATION "${CMAKE_INSTALL_LIBDIR}"
    ARCHIVE DESTINATION "${CMAKE_INSTALL_LIBDIR}"
    PUBLIC_HEADER DESTINATION "${CMAKE_INSTALL_INCLUDEDIR}/avm-hidapi"
)

include(CMakePackageConfigHelpers)

# create version file for cmake project
write_basic_package_version_file(${SUBPROJECT_NAME}ConfigVersion.cmake
    VERSION ${PROJECT_VERSION}
    COMPATIBILITY SameMajorVersion)

configure_package_config_file(
    "${CMAKE_SOURCE_DIR}/cmake/in/${SUBPROJECT_NAME}Config.cmake.in"
    "${PROJECT_BINARY_DIR}/${SUBPROJECT_NAME}Config.cmake"
    INSTALL_DESTINATION
    ${PROJECT_INSTALL_CMAKEDIR})

install(FILES "${PROJECT_BINARY_DIR}/${SUBPROJECT_NAME}Config.cmake"
        "${PROJECT_BINARY_DIR}/${SUBPROJECT_NAME}ConfigVersion.cmake"
        DESTINATION ${PROJECT_INSTALL_CMAKEDIR}
    )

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
