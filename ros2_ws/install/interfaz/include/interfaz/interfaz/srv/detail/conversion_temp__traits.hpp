// generated from rosidl_generator_cpp/resource/idl__traits.hpp.em
// with input from interfaz:srv/ConversionTemp.idl
// generated code does not contain a copyright notice

#ifndef INTERFAZ__SRV__DETAIL__CONVERSION_TEMP__TRAITS_HPP_
#define INTERFAZ__SRV__DETAIL__CONVERSION_TEMP__TRAITS_HPP_

#include <stdint.h>

#include <sstream>
#include <string>
#include <type_traits>

#include "interfaz/srv/detail/conversion_temp__struct.hpp"
#include "rosidl_runtime_cpp/traits.hpp"

namespace interfaz
{

namespace srv
{

inline void to_flow_style_yaml(
  const ConversionTemp_Request & msg,
  std::ostream & out)
{
  out << "{";
  // member: input_temp
  {
    out << "input_temp: ";
    rosidl_generator_traits::value_to_yaml(msg.input_temp, out);
    out << ", ";
  }

  // member: conversion_type
  {
    out << "conversion_type: ";
    rosidl_generator_traits::value_to_yaml(msg.conversion_type, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ConversionTemp_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: input_temp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "input_temp: ";
    rosidl_generator_traits::value_to_yaml(msg.input_temp, out);
    out << "\n";
  }

  // member: conversion_type
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "conversion_type: ";
    rosidl_generator_traits::value_to_yaml(msg.conversion_type, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ConversionTemp_Request & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace interfaz

namespace rosidl_generator_traits
{

[[deprecated("use interfaz::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaz::srv::ConversionTemp_Request & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaz::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaz::srv::to_yaml() instead")]]
inline std::string to_yaml(const interfaz::srv::ConversionTemp_Request & msg)
{
  return interfaz::srv::to_yaml(msg);
}

template<>
inline const char * data_type<interfaz::srv::ConversionTemp_Request>()
{
  return "interfaz::srv::ConversionTemp_Request";
}

template<>
inline const char * name<interfaz::srv::ConversionTemp_Request>()
{
  return "interfaz/srv/ConversionTemp_Request";
}

template<>
struct has_fixed_size<interfaz::srv::ConversionTemp_Request>
  : std::integral_constant<bool, false> {};

template<>
struct has_bounded_size<interfaz::srv::ConversionTemp_Request>
  : std::integral_constant<bool, false> {};

template<>
struct is_message<interfaz::srv::ConversionTemp_Request>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace interfaz
{

namespace srv
{

inline void to_flow_style_yaml(
  const ConversionTemp_Response & msg,
  std::ostream & out)
{
  out << "{";
  // member: converted_temp
  {
    out << "converted_temp: ";
    rosidl_generator_traits::value_to_yaml(msg.converted_temp, out);
  }
  out << "}";
}  // NOLINT(readability/fn_size)

inline void to_block_style_yaml(
  const ConversionTemp_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  // member: converted_temp
  {
    if (indentation > 0) {
      out << std::string(indentation, ' ');
    }
    out << "converted_temp: ";
    rosidl_generator_traits::value_to_yaml(msg.converted_temp, out);
    out << "\n";
  }
}  // NOLINT(readability/fn_size)

inline std::string to_yaml(const ConversionTemp_Response & msg, bool use_flow_style = false)
{
  std::ostringstream out;
  if (use_flow_style) {
    to_flow_style_yaml(msg, out);
  } else {
    to_block_style_yaml(msg, out);
  }
  return out.str();
}

}  // namespace srv

}  // namespace interfaz

namespace rosidl_generator_traits
{

[[deprecated("use interfaz::srv::to_block_style_yaml() instead")]]
inline void to_yaml(
  const interfaz::srv::ConversionTemp_Response & msg,
  std::ostream & out, size_t indentation = 0)
{
  interfaz::srv::to_block_style_yaml(msg, out, indentation);
}

[[deprecated("use interfaz::srv::to_yaml() instead")]]
inline std::string to_yaml(const interfaz::srv::ConversionTemp_Response & msg)
{
  return interfaz::srv::to_yaml(msg);
}

template<>
inline const char * data_type<interfaz::srv::ConversionTemp_Response>()
{
  return "interfaz::srv::ConversionTemp_Response";
}

template<>
inline const char * name<interfaz::srv::ConversionTemp_Response>()
{
  return "interfaz/srv/ConversionTemp_Response";
}

template<>
struct has_fixed_size<interfaz::srv::ConversionTemp_Response>
  : std::integral_constant<bool, true> {};

template<>
struct has_bounded_size<interfaz::srv::ConversionTemp_Response>
  : std::integral_constant<bool, true> {};

template<>
struct is_message<interfaz::srv::ConversionTemp_Response>
  : std::true_type {};

}  // namespace rosidl_generator_traits

namespace rosidl_generator_traits
{

template<>
inline const char * data_type<interfaz::srv::ConversionTemp>()
{
  return "interfaz::srv::ConversionTemp";
}

template<>
inline const char * name<interfaz::srv::ConversionTemp>()
{
  return "interfaz/srv/ConversionTemp";
}

template<>
struct has_fixed_size<interfaz::srv::ConversionTemp>
  : std::integral_constant<
    bool,
    has_fixed_size<interfaz::srv::ConversionTemp_Request>::value &&
    has_fixed_size<interfaz::srv::ConversionTemp_Response>::value
  >
{
};

template<>
struct has_bounded_size<interfaz::srv::ConversionTemp>
  : std::integral_constant<
    bool,
    has_bounded_size<interfaz::srv::ConversionTemp_Request>::value &&
    has_bounded_size<interfaz::srv::ConversionTemp_Response>::value
  >
{
};

template<>
struct is_service<interfaz::srv::ConversionTemp>
  : std::true_type
{
};

template<>
struct is_service_request<interfaz::srv::ConversionTemp_Request>
  : std::true_type
{
};

template<>
struct is_service_response<interfaz::srv::ConversionTemp_Response>
  : std::true_type
{
};

}  // namespace rosidl_generator_traits

#endif  // INTERFAZ__SRV__DETAIL__CONVERSION_TEMP__TRAITS_HPP_
