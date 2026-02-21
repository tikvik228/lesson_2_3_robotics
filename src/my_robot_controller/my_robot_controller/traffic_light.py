#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String  # Импортируем тип сообщения


class TrafficLight(Node):
    """
    Узел-издатель, который публикует цвет светофора
    """
    
    def __init__(self):
        super().__init__('traffic_light')
        
        # Создаём Publisher
        self.publisher_ = self.create_publisher(
            String,           # тип сообщения
            'tr_light',     # имя топика
            10                # размер очереди
        )
        
        # Таймер для публикации каждые 0.5 секунды
        self.timer = self.create_timer(3, self.publish_news)
        
        # Счётчик сообщений
        self.colors = ["RED", "YELLOW", "GREEN"]
        self.num = 0
        
        
        self.get_logger().info('светофор запущен!')
    
    def publish_news(self):
        """
        Функция публикации цвета.
        """
        # Создаём сообщение
        msg = String()
        msg.data = self.colors[self.num % 3]
        
        # Публикуем сообщение
        self.publisher_.publish(msg)
        
        # Выводим в лог
        self.get_logger().info(f'цвет: "{msg.data}"')
        
        self.num += 1


def main(args=None):
    rclpy.init(args=args)
    node = TrafficLight()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()