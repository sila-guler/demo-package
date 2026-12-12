from pydantic import validator, Field
from typing import List, Optional, Union, Literal
from sdks.novavision.src.base.model import Package, Config, Inputs, Configs, Outputs, Response, Request, Output, Input, Image


# =====================================================================
# INPUTS / OUTPUTS
# =====================================================================

class InputImage(Input):
    name: Literal["inputImage"] = "inputImage"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Image"


class InputImageOne(Input):
    name: Literal["inputImageOne"] = "inputImageOne"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Image One"


class InputImageTwo(Input):
    name: Literal["inputImageTwo"] = "inputImageTwo"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Image Two"


class OutputImage(Output):
    name: Literal["outputImage"] = "outputImage"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Image"


class OutputBlendedImage(Output):
    name: Literal["outputBlendedImage"] = "outputBlendedImage"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Blended Image"


class OutputDifferenceImage(Output):
    name: Literal["outputDifferenceImage"] = "outputDifferenceImage"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get('value')
        if isinstance(value, Image):
            return "object"
        elif isinstance(value, list):
            return "list"

    class Config:
        title = "Difference Image"


# =====================================================================
# EXECUTOR 1 - Filter (1 input, 1 output)
# dependentDropdown: Blur | Threshold
# =====================================================================

# --- Option 1: Blur -> textInput (number) + dropdownlist ---

class ConfigBlurKernelSize(Config):
    """
    Size of the blur kernel. Must be a positive odd number.
    """
    name: Literal["ConfigBlurKernelSize"] = "ConfigBlurKernelSize"
    value: int = Field(default=5)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Kernel Size"
        json_schema_extra = {
            "shortDescription": "Blur Kernel Size"
        }


class BlurTypeGaussian(Config):
    name: Literal["Gaussian"] = "Gaussian"
    value: Literal["Gaussian"] = "Gaussian"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Gaussian"


class BlurTypeMedian(Config):
    name: Literal["Median"] = "Median"
    value: Literal["Median"] = "Median"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Median"


class ConfigBlurType(Config):
    """
    Select the blur algorithm.
    """
    name: Literal["ConfigBlurType"] = "ConfigBlurType"
    value: Union[BlurTypeGaussian, BlurTypeMedian]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Blur Type"
        json_schema_extra = {
            "shortDescription": "Blur Algorithm"
        }


class FilterBlur(Config):
    configBlurKernelSize: ConfigBlurKernelSize
    configBlurType: ConfigBlurType
    name: Literal["FilterBlur"] = "FilterBlur"
    value: Literal["Blur"] = "Blur"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Blur"


# --- Option 2: Threshold -> textInput (number) + dropdownlist ---

class ConfigThresholdValue(Config):
    """
    Pixel intensity threshold (0-255).
    """
    name: Literal["ConfigThresholdValue"] = "ConfigThresholdValue"
    value: int = Field(default=127)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Threshold Value"
        json_schema_extra = {
            "shortDescription": "Threshold (0-255)"
        }


class ThresholdInvertTrue(Config):
    name: Literal["ThresholdInvertTrue"] = "ThresholdInvertTrue"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class ThresholdInvertFalse(Config):
    name: Literal["ThresholdInvertFalse"] = "ThresholdInvertFalse"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigThresholdInvert(Config):
    """
    If enabled, inverts the binary output (white <-> black).
    """
    name: Literal["ConfigThresholdInvert"] = "ConfigThresholdInvert"
    value: Union[ThresholdInvertFalse, ThresholdInvertTrue]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Invert"
        json_schema_extra = {
            "shortDescription": "Invert Output"
        }


class FilterThreshold(Config):
    configThresholdValue: ConfigThresholdValue
    configThresholdInvert: ConfigThresholdInvert
    name: Literal["FilterThreshold"] = "FilterThreshold"
    value: Literal["Threshold"] = "Threshold"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Threshold"


# --- The dependentDropdown of Executor 1 ---

class ConfigFilterType(Config):
    """
    Select the filter to apply to the image.
    """
    name: Literal["ConfigFilterType"] = "ConfigFilterType"
    value: Union[FilterBlur, FilterThreshold]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Filter Type"
        json_schema_extra = {
            "shortDescription": "Filter Type"
        }


class FilterInputs(Inputs):
    inputImage: InputImage


class FilterConfigs(Configs):
    configFilterType: ConfigFilterType


class FilterOutputs(Outputs):
    outputImage: OutputImage


class FilterRequest(Request):
    inputs: Optional[FilterInputs]
    configs: FilterConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class FilterResponse(Response):
    outputs: FilterOutputs


class FilterExecutor(Config):
    name: Literal["Filter"] = "Filter"
    value: Union[FilterRequest, FilterResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Filter"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }


# =====================================================================
# EXECUTOR 2 - Blend (2 inputs, 2 outputs)
# dependentDropdown: Weighted | Maximum
# =====================================================================

# --- Option 1: Weighted -> textInput (number) + dropdownlist ---

class ConfigWeightedAlpha(Config):
    """
    Weight of the first image (0.0-1.0). The second image gets 1 - alpha.
    """
    name: Literal["ConfigWeightedAlpha"] = "ConfigWeightedAlpha"
    value: float = Field(default=0.5)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Alpha"
        json_schema_extra = {
            "shortDescription": "Weight of Image One"
        }


class WeightedGrayscaleTrue(Config):
    name: Literal["WeightedGrayscaleTrue"] = "WeightedGrayscaleTrue"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class WeightedGrayscaleFalse(Config):
    name: Literal["WeightedGrayscaleFalse"] = "WeightedGrayscaleFalse"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigWeightedGrayscale(Config):
    """
    If enabled, both outputs are converted to grayscale.
    """
    name: Literal["ConfigWeightedGrayscale"] = "ConfigWeightedGrayscale"
    value: Union[WeightedGrayscaleFalse, WeightedGrayscaleTrue]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Grayscale"
        json_schema_extra = {
            "shortDescription": "Grayscale Output"
        }


class BlendWeighted(Config):
    configWeightedAlpha: ConfigWeightedAlpha
    configWeightedGrayscale: ConfigWeightedGrayscale
    name: Literal["BlendWeighted"] = "BlendWeighted"
    value: Literal["Weighted"] = "Weighted"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Weighted"


# --- Option 2: Maximum -> textInput (number) + dropdownlist ---

class ConfigMaximumBrightness(Config):
    """
    Brightness offset added to the result (-100 to 100).
    """
    name: Literal["ConfigMaximumBrightness"] = "ConfigMaximumBrightness"
    value: int = Field(default=0)
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Brightness"
        json_schema_extra = {
            "shortDescription": "Brightness Offset"
        }


class MaximumNormalizeTrue(Config):
    name: Literal["MaximumNormalizeTrue"] = "MaximumNormalizeTrue"
    value: Literal[True] = True
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Enable"


class MaximumNormalizeFalse(Config):
    name: Literal["MaximumNormalizeFalse"] = "MaximumNormalizeFalse"
    value: Literal[False] = False
    type: Literal["bool"] = "bool"
    field: Literal["option"] = "option"

    class Config:
        title = "Disable"


class ConfigMaximumNormalize(Config):
    """
    If enabled, the difference image is stretched to the full 0-255 range.
    """
    name: Literal["ConfigMaximumNormalize"] = "ConfigMaximumNormalize"
    value: Union[MaximumNormalizeFalse, MaximumNormalizeTrue]
    type: Literal["object"] = "object"
    field: Literal["dropdownlist"] = "dropdownlist"

    class Config:
        title = "Normalize Difference"
        json_schema_extra = {
            "shortDescription": "Normalize Difference"
        }


class BlendMaximum(Config):
    configMaximumBrightness: ConfigMaximumBrightness
    configMaximumNormalize: ConfigMaximumNormalize
    name: Literal["BlendMaximum"] = "BlendMaximum"
    value: Literal["Maximum"] = "Maximum"
    type: Literal["string"] = "string"
    field: Literal["option"] = "option"

    class Config:
        title = "Maximum"


# --- The dependentDropdown of Executor 2 ---

class ConfigBlendMode(Config):
    """
    Select how the two images are combined.
    """
    name: Literal["ConfigBlendMode"] = "ConfigBlendMode"
    value: Union[BlendWeighted, BlendMaximum]
    type: Literal["object"] = "object"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Blend Mode"
        json_schema_extra = {
            "shortDescription": "Blend Mode"
        }


class BlendInputs(Inputs):
    inputImageOne: InputImageOne
    inputImageTwo: InputImageTwo


class BlendConfigs(Configs):
    configBlendMode: ConfigBlendMode


class BlendOutputs(Outputs):
    outputBlendedImage: OutputBlendedImage
    outputDifferenceImage: OutputDifferenceImage


class BlendRequest(Request):
    inputs: Optional[BlendInputs]
    configs: BlendConfigs

    class Config:
        json_schema_extra = {
            "target": "configs"
        }


class BlendResponse(Response):
    outputs: BlendOutputs


class BlendExecutor(Config):
    name: Literal["Blend"] = "Blend"
    value: Union[BlendRequest, BlendResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Blend"
        json_schema_extra = {
            "target": {
                "value": 0
            }
        }


# =====================================================================
# PACKAGE
# =====================================================================

class ConfigExecutor(Config):
    """
    Select the operation:
    'Filter' applies a filter to one image.
    'Blend' combines two images and also returns their difference.
    """
    name: Literal["ConfigExecutor"] = "ConfigExecutor"
    value: Union[FilterExecutor, BlendExecutor]
    type: Literal["executor"] = "executor"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"
    restart: Literal[True] = True

    class Config:
        title = "Task"
        json_schema_extra = {
            "shortDescription": "Operation"
        }


class PackageConfigs(Configs):
    executor: ConfigExecutor


class PackageModel(Package):
    name: Literal["DemoPackage"] = "DemoPackage"
    configs: PackageConfigs
    type: Literal["capsule"] = "capsule"
