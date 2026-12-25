#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/float64.hpp"
#include "std_srvs/srv/empty.hpp"

class EmergencyAnalyzer : public rclcpp::Node{
public:
  EmergencyAnalyzer() : Node("emergency_analyzer"),
                        temp_received_(false),
                        speed_received_(false),
                        temperature_(0.0),
                        speed_(0.0),
                        emergency_triggered_(false)
  {
    temp_sub_ = this->create_subscription<std_msgs::msg::Float64>(
      "/temperature", 10,
      std::bind(&EmergencyAnalyzer::temp_callback, this, std::placeholders::_1)
    );

    speed_sub_ = this->create_subscription<std_msgs::msg::Float64>(
      "/speed", 10,
      std::bind(&EmergencyAnalyzer::speed_callback, this, std::placeholders::_1)
    );

    client_ = this->create_client<std_srvs::srv::Empty>("/emergency_stop");

    RCLCPP_INFO(this->get_logger(), "Emergency Analyzer started...");
  }

private:
  void temp_callback(const std_msgs::msg::Float64::SharedPtr msg){
    temperature_ = msg->data;
    temp_received_ = true;
    analyze();
  }

  void speed_callback(const std_msgs::msg::Float64::SharedPtr msg){
    speed_ = msg->data;
    speed_received_ = true;
    analyze();
  }

  void analyze(){
    if(!temp_received_ || !speed_received_) return;

    RCLCPP_INFO(this->get_logger(),
      "Temperature: %.2f C | Speed: %.2f m/s",
      temperature_, speed_
    );

    if(temperature_ < 30.0 && speed_ < 1.0) RCLCPP_INFO(this->get_logger(), "INFO: Robot in safe idle mode");
    if(temperature_ > 70.0 || speed_ > 4.5) RCLCPP_ERROR(this->get_logger(), "CRITICAL: Emergency Stop Activated!");
    if(!emergency_triggered_){
        call_emergency_stop();
        emergency_triggered_ = true;
    }
    else emergency_triggered_ = false;
  }

  void call_emergency_stop(){
    if(!client_->wait_for_service(std::chrono::seconds(2))){
      RCLCPP_WARN(this->get_logger(), "Service /emergency_stop not available!");
      return;
    }

    auto request = std::make_shared<std_srvs::srv::Empty::Request>();
    client_->async_send_request(request);
  }

  rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr temp_sub_;
  rclcpp::Subscription<std_msgs::msg::Float64>::SharedPtr speed_sub_;
  rclcpp::Client<std_srvs::srv::Empty>::SharedPtr client_;

  bool temp_received_;
  bool speed_received_;
  double temperature_;
  double speed_;

  bool emergency_triggered_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<EmergencyAnalyzer>());
  rclcpp::shutdown();
  return 0;
}
