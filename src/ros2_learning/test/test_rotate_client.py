from __future__ import annotations

import rclpy

from ros2_learning.rotate_client import RotateClient


def test_wait_for_server_timeout(monkeypatch) -> None:
    rclpy.init()
    node = RotateClient()
    try:
        monkeypatch.setattr(node.client, 'server_is_ready', lambda: False)
        assert node.wait_for_server(timeout_sec=0.05) is False
    finally:
        node.destroy_node()
        rclpy.try_shutdown()
