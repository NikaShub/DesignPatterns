class VideoFile:
    def __init__(self, filename: str) -> None:
        self.filename = filename


class OggCompressionCodec:
    codec_type = "ogg"


class MPEG4CompressionCodec:
    codec_type = "mp4"


class CodecFactory:
    @staticmethod
    def extract(file: VideoFile) -> str:
        if file.filename.endswith(".ogg"):
            return "ogg"
        return "mp4"


class BitrateReader:
    @staticmethod
    def read(filename: str, source_codec: str) -> str:
        print(f"Reading '{filename}' using {source_codec} codec.")
        return f"buffer({filename})"

    @staticmethod
    def convert(buffer: str, destination_codec) -> str:
        print(f"Converting {buffer} to {destination_codec.codec_type}.")
        return f"converted({buffer} -> {destination_codec.codec_type})"


class AudioMixer:
    def fix(self, result: str) -> str:
        print("Fixing audio...")
        return f"{result} + fixed_audio"