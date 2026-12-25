#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"

class RobotAnalyzer : public rclcpp::Node{
public:
  RobotAnalyzer() : Node("robot_analyzer"),
                    gps_received_(false),
                    battery_received_(false),
                    current_location_(0.0),
                    battery_level_(0.0)
  {
    gps_sub_ = this->create_subscription<std_msgs::msg::Float64>(
      "/gps", 10,
      std::bind(&RobotAnalyzer::gps_callback, this, std::placeholders::_1)
    );

    battery_sub_ = this->create_subscription<std_msgs::msg::Float64>(
      "/battery", 10,
      std::bind(&RobotAnalyzer::battery_callback, this, std::placeholders::_1)
    );
    RCLCPP_INFO(this->get_logger(), "Robot Analyzer started...");
  }

private:
  void gps_callback(const std_msgs::msg::Float64::SharedPtr msg){
    current_location_ = msg->data;
    gps_received_ = true;
    analyze();
  }

  void battery_callback(const std_msgs::msg::Float64::SharedPtr msg){
    battery_level_ = msg->data;
    battery_received_ = true;
    analyze();
  }

  void analyze(){
    if(!gps_received_ || !battery_received_) return;

    double consumption = current_location_ * 0.1;
    if(consumption <= 0.0001) consumption = 0.0001;

    double estimated_time = battery_level_ / consumption;

    RCLCPP_INFO(this->get_logger(),
      "Location: %.2f | Battery: %.2f%% | Estimated Time: %.2f s",
      current_location_, battery_level_, estimated_time
    );

    if(estimated_time < 10.0) RCLCPP_ERROR(this->get_logger(), "CRITICAL: Robot needs charging!");
  }

  rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr gps_sub_;
  rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr battery_sub_;

  bool gps_received_;
  bool battery_received_;
  double current_location_;
  double battery_level_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<RobotAnalyzer>());
  rclcpp::shutdown();
  return 0;
}
