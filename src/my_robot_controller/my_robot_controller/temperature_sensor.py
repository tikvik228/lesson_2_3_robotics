#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, Bool


class TemperatureSensor(Node):
    """
    Симулятор температуры робота.
    """

    def __init__(self):
        super().__init__('temperature_sensor')

        # Начальные параметры
        self.temperature_level = 25.0  # градусы 
        self.is_robot_moving = False  # движется ли робот

        # Publisher для уровня температуры 
        self.temperature_publisher = self.create_publisher(
            Float32,
            '/temperature',
            10
        )

        # Subscriber для состояния моторов
        self.motor_subscriber = self.create_subscription(
            Bool,
            '/motor_state',
            self.motor_state_callback,
            10
        )

        # Таймер для разрядки батареи (каждые 2 секунды)
        self.timer = self.create_timer(2.0, self.update_temperature)

        self.get_logger().info('Temperature Node started - Initial temp: 25')

    def motor_state_callback(self, msg):
        """
        Получаем информацию о состоянии моторов.
        """
        self.is_robot_moving = msg.data

    def update_temperature(self):
        """
        Обновление уровня батареи.
        """
        
        if self.temperature_level > 80.0:
            self.battery_level = 80.0
            self.get_logger().error('Too high temperature! Robot shutdown.')
            return

        # Разрядка зависит от состояния моторов
        if self.is_robot_moving:
            discharge_rate = -1 * 2.0  # +2 при движении
            self.get_logger().warn(f'temperature grows fast (moving): {self.temperature_level:.1f}')
        else:
            discharge_rate = 1.0  # -1 в покое

        self.temperature_level -= discharge_rate

        # Публикуем текущий уровень
        msg = Float32()
        msg.data = max(0.0, self.temperature_level)
        self.temperature_publisher.publish(msg)

        if self.temperature_level < 25.0:
            self.temperature_level = 25.0

        # Предупреждения о низком заряде
        if self.temperature_level <= 80.0 and self.temperature_level >= 70.0:
            self.get_logger().warn(f'high temperature: {self.temperature_level:.1f}')
        elif 25.0 <= self.temperature_level <= 80.0:
            self.get_logger().info(f'temperature level: {self.temperature_level:.1f}')


def main(args=None):
    rclpy.init(args=args)
    node = TemperatureSensor()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()