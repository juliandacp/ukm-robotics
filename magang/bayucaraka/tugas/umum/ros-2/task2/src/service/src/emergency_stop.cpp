#include <memory>

#include "rclcpp/rclcpp.hpp"
#include "std_srvs/srv/empty.hpp"

class EmergencyStop : public rclcpp::Node{
public:
  EmergencyStop() : Node("emergency_stop"){
    service_ = this->create_service<std_srvs::srv::Empty>(
      "/emergency_stop",
      std::bind(&EmergencyStop::handle_stop, this,
                std::placeholders::_1, std::placeholders::_2)
    );

    RCLCPP_INFO(this->get_logger(), "Emergency Stop started...");
  }

private:
  void handle_stop(
    const std::shared_ptr<std_srvs::srv::Empty::Request> request,
    const std::shared_ptr<std_srvs::srv::Empty::Response> response)
  {
    (void)request;
    (void)response;

    RCLCPP_ERROR(this->get_logger(), "Robot stopped by emergency!");
  }

  rclcpp::Service<std_srvs::srv::Empty>::SharedPtr service_;
};

int main(int argc, char * argv[]){
  rclcpp::init(argc, argv);
  rclcpp::spin(std::make_shared<EmergencyStop>());
  rclcpp::shutdown();
  return 0;
}
