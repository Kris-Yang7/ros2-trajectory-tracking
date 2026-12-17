#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

class SineListener : public rclcpp::Node
{
public:
  SineListener() : Node("cpp_sine_listener")
  {
    sub_ = create_subscription<std_msgs::msg::Float64>(
        "sine", 10,
        [this](const std_msgs::msg::Float64::SharedPtr msg) {
            RCLCPP_INFO(this->get_logger(), "%.4f", msg->data);
        
        });
  }

private:
  rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr sub_;
};

int main(int argc, char ** argv)
{
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<SineListener>());
  rclcpp::shutdown();
  return 0;
}