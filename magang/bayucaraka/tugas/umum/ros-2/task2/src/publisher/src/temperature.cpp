#include <chrono>
#include <functional>
#include <memory>
#include <random>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using namespace std::chrono_literals;

class TemperaturePublisher : public rclcpp::Node{
public:
  TemperaturePublisher() : Node("temperature_publisher"), gen_(rd_()), dist_(25.0, 80.0){
    publisher_ = this->create_publisher<std_msgs::msg::Float64>("/temperature", 10);
    timer_ = this->create_wall_timer(
      1000ms, std::bind(&TemperaturePublisher::publish_temperature, this)
    );
    RCLCPP_INFO(this->get_logger(), "Temperature Publisher started...");
  }

private:
  void publish_temperature(){
    double temp = dist_(gen_);

    auto msg = std_msgs::msg::Float64();
    msg.data = temp;

    publisher_->publish(msg);
    RCLCPP_INFO(this->get_logger(), "Publishing Temperature: %.2f C", msg.data);

    if(temp > 70.0) RCLCPP_WARN(this->get_logger(), "WARNING: Overheat!");
  }

  rclcpp::Publisher<std_msgs::msg::Float64>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;

  std::random_device rd_;
  std::mt19937 gen_;
  std::uniform_real_distribution<double> dist_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<TemperaturePublisher>());
  rclcpp::shutdown();
  return 0;
}
