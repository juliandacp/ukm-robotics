#include <chrono>
#include <functional>
#include <memory>
#include <random>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

using namespace std::chrono_literals;

class SpeedPublisher : public rclcpp::Node{
public:
  SpeedPublisher() : Node("speed_publisher"), gen_(rd_()), dist_(0.5, 5.0){
    publisher_ = this->create_publisher<std_msgs::msg::Float64>("/speed", 10);
    timer_ = this->create_wall_timer(
      1000ms, std::bind(&SpeedPublisher::publish_speed, this)
    );
    RCLCPP_INFO(this->get_logger(), "Speed Publisher started...");
  }

private:
  void publish_speed(){
    double spd = dist_(gen_);

    auto msg = std_msgs::msg::Float64();
    msg.data = spd;

    publisher_->publish(msg);
    RCLCPP_INFO(this->get_logger(), "Publishing Speed: %.2f m/s", msg.data);
  }

  rclcpp::Publisher<std_msgs::msg::Float64>::SharedPtr publisher_;
  rclcpp::TimerBase::SharedPtr timer_;

  std::random_device rd_;
  std::mt19937 gen_;
  std::uniform_real_distribution<double> dist_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<SpeedPublisher>());
  rclcpp::shutdown();
  return 0;
}
