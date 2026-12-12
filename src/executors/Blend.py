import os
import sys
import cv2
import numpy as np

sys.path.append(os.path.join(os.path.dirname(__file__), '../../../../'))

from sdks.novavision.src.media.image import Image
from sdks.novavision.src.base.capsule import Capsule
from sdks.novavision.src.helper.executor import Executor
from capsules.DemoPackage.src.utils.response import build_response_blend
from capsules.DemoPackage.src.models.PackageModel import PackageModel


def match_size(frame_one, frame_two):
    # İkinci görüntüyü birinciyle aynı boyuta ve kanal sayısına getir
    h, w = frame_one.shape[:2]
    if frame_two.shape[:2] != (h, w):
        frame_two = cv2.resize(frame_two, (w, h))
    if frame_one.ndim != frame_two.ndim:
        if frame_one.ndim == 2:
            frame_two = cv2.cvtColor(frame_two, cv2.COLOR_BGR2GRAY)
        else:
            frame_two = cv2.cvtColor(frame_two, cv2.COLOR_GRAY2BGR)
    return frame_one, frame_two


def to_gray(frame):
    return frame if frame.ndim == 2 else cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)


def blend_weighted(frame_one, frame_two, alpha, grayscale):
    frame_one, frame_two = match_size(frame_one, frame_two)
    alpha = min(1.0, max(0.0, float(alpha)))
    blended = cv2.addWeighted(frame_one, alpha, frame_two, 1.0 - alpha, 0)
    difference = cv2.absdiff(frame_one, frame_two)
    if grayscale:
        blended, difference = to_gray(blended), to_gray(difference)
    return blended, difference


def blend_maximum(frame_one, frame_two, brightness, normalize):
    frame_one, frame_two = match_size(frame_one, frame_two)
    brightness = min(100, max(-100, int(brightness)))
    blended = np.maximum(frame_one, frame_two)
    blended = cv2.convertScaleAbs(blended, alpha=1.0, beta=brightness)
    difference = cv2.absdiff(frame_one, frame_two)
    if normalize:
        difference = cv2.normalize(difference, None, 0, 255, cv2.NORM_MINMAX)
    return blended, difference


class Blend(Capsule):
    def __init__(self, request, bootstrap):
        super().__init__(request, bootstrap)
        self.request.model = PackageModel(**(self.request.data))
        self.image_one = self.request.get_param("inputImageOne")
        self.image_two = self.request.get_param("inputImageTwo")
        self.blend_mode = self.request.get_param("ConfigBlendMode")
        if self.blend_mode == "Weighted":
            self.alpha = self.request.get_param("ConfigWeightedAlpha")
            self.grayscale = self.request.get_param("ConfigWeightedGrayscale")
        elif self.blend_mode == "Maximum":
            self.brightness = self.request.get_param("ConfigMaximumBrightness")
            self.normalize = self.request.get_param("ConfigMaximumNormalize")

    @staticmethod
    def bootstrap(config: dict) -> dict:
        # Bu paket model ağırlığı yüklemiyor
        return {}

    def blend(self, frame_one, frame_two):
        if self.blend_mode == "Weighted":
            return blend_weighted(frame_one, frame_two, self.alpha, self.grayscale)
        return blend_maximum(frame_one, frame_two, self.brightness, self.normalize)

    def run(self):
        img_one = Image.get_frame(img=self.image_one, redis_db=self.redis_db)
        img_two = Image.get_frame(img=self.image_two, redis_db=self.redis_db)
        blended, difference = self.blend(img_one.value, img_two.value)
        img_one.value = blended
        img_two.value = difference
        self.output_blended = Image.set_frame(img=img_one, package_uID=self.uID, redis_db=self.redis_db)
        self.output_difference = Image.set_frame(img=img_two, package_uID=self.uID, redis_db=self.redis_db)
        packageModel = build_response_blend(context=self)
        return packageModel


if "__main__" == __name__:
    Executor(sys.argv[1]).run()
