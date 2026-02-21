#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class Car(Node):
    """
    Узел-подписчик, который получает цвета светофора и реагирует на них.
    """
    
    def __init__(self):
        super().__init__('car')
        
        # Создаём Subscriber
        self.subscriber_ = self.create_subscription(
            String,                    # тип сообщения
            '/tr_light',              # имя топика
            self.callback_news,        # функция обработки
            10                         # размер очереди
        )
        
        self.get_logger().info('машина готова принимать цвета!')
    
    def callback_news(self, msg):
        """
        Эта функция вызывается при получении каждого сообщения.
        """
        mess = ''
        if msg.data == "RED":
            mess = "Остановка!"
        elif msg.data == "YELLOW":
            mess = "Замедляюсь..."
        elif msg.data == "GREEN":
            mess = "Еду!"
        self.get_logger().info(mess)


def main(args=None):
    rclpy.init(args=args)
    node = Car()
    rclpy.spin(node)
    rclpy.shutdown()


if __name__ == '__main__':
    main()