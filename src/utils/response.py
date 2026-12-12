from sdks.novavision.src.helper.package import PackageHelper
from capsules.DemoPackage.src.models.PackageModel import PackageConfigs, ConfigExecutor, PackageModel, OutputImage, FilterOutputs, FilterResponse, FilterExecutor, OutputBlendedImage, OutputDifferenceImage, BlendOutputs, BlendResponse, BlendExecutor


def build_response_filter(context):
    outputImage = OutputImage(value=context.output_image)
    filterOutputs = FilterOutputs(outputImage=outputImage)
    filterResponse = FilterResponse(outputs=filterOutputs)
    filterExecutor = FilterExecutor(value=filterResponse)
    executor = ConfigExecutor(value=filterExecutor)
    packageConfigs = PackageConfigs(executor=executor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)
    packageModel = package.build_model(context)
    return packageModel


def build_response_blend(context):
    outputBlendedImage = OutputBlendedImage(value=context.output_blended)
    outputDifferenceImage = OutputDifferenceImage(value=context.output_difference)
    blendOutputs = BlendOutputs(outputBlendedImage=outputBlendedImage, outputDifferenceImage=outputDifferenceImage)
    blendResponse = BlendResponse(outputs=blendOutputs)
    blendExecutor = BlendExecutor(value=blendResponse)
    executor = ConfigExecutor(value=blendExecutor)
    packageConfigs = PackageConfigs(executor=executor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)
    packageModel = package.build_model(context)
    return packageModel
