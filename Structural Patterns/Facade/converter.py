from subsystem import (
    VideoFile,
    OggCompressionCodec,
    MPEG4CompressionCodec,
    CodecFactory,
    BitrateReader,
    AudioMixer,
)


class VideoConverter:
    def convert(self, filename: str, format: str) -> str:
        file = VideoFile(filename)
        source_codec = CodecFactory.extract(file)

        if format == "mp4":
            destination_codec = MPEG4CompressionCodec()
        else:
            destination_codec = OggCompressionCodec()

        buffer = BitrateReader.read(filename, source_codec)
        result = BitrateReader.convert(buffer, destination_codec)
        result = AudioMixer().fix(result)

        return f"Saved: {filename.split('.')[0]}.{format} [{result}]"