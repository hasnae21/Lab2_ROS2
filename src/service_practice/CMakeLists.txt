cmake_minimum_required(VERSION 3.8)
project(service_practice)

find_package(ament_cmake REQUIRED)
find_package(rosidl_default_generators REQUIRED)
find_package(example_interfaces REQUIRED)
find_package(geometry_msgs REQUIRED)

rosidl_generate_interfaces(${PROJECT_NAME}
  "srv/Calculator.srv"
  "srv/GetTurtlePose.srv"
)

ament_package()