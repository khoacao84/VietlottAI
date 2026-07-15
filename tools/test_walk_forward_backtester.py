from training.walk_forward_backtester import (
    WalkForwardBacktester
)

bt = WalkForwardBacktester()

bt.add_result(2)
bt.add_result(3)
bt.add_result(1)

print(bt.summary())