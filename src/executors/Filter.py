import os
import sys
import cv2

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.capsule import Capsule
from sdks.novavision.src.helper.executor import Executor
from capsules.DemoPackage.src.utils.response import build_response_filter
from capsules.DemoPackage.src.models.PackageModel import PackageModel


def apply_blur(frame, kernel_size, blur_type):
    # Kernel boyutu pozitif ve tek sayı olmalı (OpenCV şartı)
    kernel_size = max(1, int(kernel_size))
    if kernel_size % 2 == 0:
        kernel_size += 1
    if blur_type == "Median":
        return cv2.medianBlur(frame, kernel_size)
    return cv2.GaussianBlur(frame, (kernel_size, kernel_size), 0)


def apply_threshold(frame, threshold_value, invert):
    gray = frame if frame.ndim == 2 else cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    threshold_value = min(255, max(0, int(threshold_value)))
    mode = cv2.THRESH_BINARY_INV if invert else cv2.THRESH_BINARY
    _, result = cv2.threshold(gray, threshold_value, 255, mode)
    return result


class Filter(Capsule):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))
        self.input_image = self.request.get_param("inputImage")
        self.filter_type = self.request.get_param("ConfigFilterType")
        if self.filter_type == "Blur":
            self.kernel_size = self.request.get_param("ConfigBlurKernelSize")
            self.blur_type = self.request.get_param("ConfigBlurType")
        elif self.filter_type == "Threshold":
            self.threshold_value = self.request.get_param("ConfigThresholdValue")
            self.invert = self.request.get_param("ConfigThresholdInvert")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        # Bu paket model ağırlığı yüklemiyor
        return {}

    def apply_filter(self, frame):
        if self.filter_type == "Blur":
            return apply_blur(frame, self.kernel_size, self.blur_type)
        return apply_threshold(frame, self.threshold_value, self.invert)

    def run(self):
        img = Image.get_frame(img=self.input_image, redis_db=self.redis_db)
        img.value = self.apply_filter(img.value)
        self.output_image = Image.set_frame(img=img, package_uID=self.uID, redis_db=self.redis_db)
        packageModel = build_response_filter(context=self)
        return packageModel


if "__main__" == __name__:
    Executor(sys.argv[1]).run()
