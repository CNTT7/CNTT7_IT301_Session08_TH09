"""Đo kích thước một node và bộ nhớ đỉnh khi tạo nhiều node."""
import gc
import sys
import tracemalloc

from nhat_ky_bom import Node


class SlottedNode:
    """Node cùng thuộc tính với Node, nhưng khai báo vùng lưu thuộc tính bằng slots."""

    __slots__ = ("value", "next")

    def __init__(self, value, next=None):
        self.value = value
        self.next = next


def peak_memory(node_type, count):
    """Đo bộ nhớ đỉnh cho danh sách node; loại bỏ phép đo khỏi lần tiếp theo."""
    gc.collect()
    tracemalloc.start()
    nodes = [node_type(index) for index in range(count)]
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    del nodes
    return peak


def main():
    ordinary = Node(1)
    slotted = SlottedNode(1)
    ordinary_size = sys.getsizeof(ordinary) + sys.getsizeof(ordinary.__dict__)
    slotted_size = sys.getsizeof(slotted)

    print("Kích thước một node thường (gồm __dict__): {} bytes".format(ordinary_size))
    print("Kích thước một node có __slots__: {} bytes".format(slotted_size))
    print(
        "Bộ nhớ đỉnh khi tạo 100.000 node thường: {} bytes".format(
            peak_memory(Node, 100000)
        )
    )
    print(
        "Bộ nhớ đỉnh khi tạo 100.000 node có __slots__: {} bytes".format(
            peak_memory(SlottedNode, 100000)
        )
    )


if __name__ == "__main__":
    main()
