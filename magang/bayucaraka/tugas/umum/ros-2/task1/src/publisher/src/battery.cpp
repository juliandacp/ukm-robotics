#include <chrono>
#include <functional>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using namespace std::chrono_literals;

class BatteryPublisher : public rclcpp::Node{
public:
  BatteryPublisher() : Node("battery_publisher"), battery_level_(100.0){
    publisher_ = this->create_publisher<std_msgs::msg::Float64>("/battery", 10);
    timer_ = this->create_wall_timer(
      1000ms, std::bind(&BatteryPublisher::publish_battery, this)
    );
    RCLCPP_INFO(this->get_logger(), "Battery Publisher started...");
  }

private:
  void publish_battery(){
    auto msg = std_msgs::msg::Float64();
    msg.data = battery_level_;

    publisher_->publish(msg);
    RCLCPP_INFO(this->get_logger(), "Publishing Battery: %.2f%%", msg.data);

    if(battery_level_ < 20.0) RCLCPP_WARN(this->get_logger(), "WARNING: Battery Low!");
    battery_level_ -= 2.0;
    if(battery_level_ < 0.0) battery_level_ = 0.0;
  }

  rclcpp::Publisher<std_msgs::msg::Float64>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  double battery_level_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<BatteryPublisher>());
  rclcpp::shutdown();
  return 0;
}
