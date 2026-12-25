#include <chrono>
#include <functional>
#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using namespace std::chrono_literals;

class LocationPublisher : public rclcpp::Node{
public:
  LocationPublisher() : Node("location_publisher"), current_location_(1.0){
    publisher_ = this->create_publisher<std_msgs::msg::Float64>("/gps", 10);

    timer_ = this->create_wall_timer(
      1000ms, std::bind(&LocationPublisher::publish_location, this)
    );
    RCLCPP_INFO(this->get_logger(), "Location Publisher started...");
  }

private:
  void publish_location(){
    auto msg = std_msgs::msg::Float64();
    msg.data = current_location_;

    publisher_->publish(msg);
    RCLCPP_INFO(this->get_logger(), "Publishing GPS: %.2f", msg.data);

    current_location_ += 1.0;
  }

  rclcpp::Publisher<std_msgs::msg::Float64>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;
  double current_location_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<LocationPublisher>());
  rclcpp::shutdown();
  return 0;
}
