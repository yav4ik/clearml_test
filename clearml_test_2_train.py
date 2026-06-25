from clearml import Task
import argparse
import random
import time

task = Task.init(
    project_name="test_claerml",
    task_name="test_train_immitation",
)

parser = argparse.ArgumentParser()
parser.add_argument("--lr", type=float, default=1e-4)
parser.add_argument("--epochs", type=int, default=5)
parser.add_argument("--batch-size", type=int, default=4)
args = parser.parse_args()

logger = task.get_logger()

for epoch in range(args.epochs):
    loss = 1.0 / (epoch + 1) + random.random() * 0.05
    miou = 0.4 + epoch * 0.03 + random.random() * 0.01

    logger.report_scalar(
        title="loss",
        series="train",
        value=loss,
        iteration=epoch,
    )

    logger.report_scalar(
        title="mIoU",
        series="val",
        value=miou,
        iteration=epoch,
    )

    print(f"epoch={epoch}, loss={loss:.4f}, miou={miou:.4f}")
    time.sleep(1)