from converter import VideoConverter


def main() -> None:
    converter = VideoConverter()
    mp4_video = converter.convert("funny-cats-video.ogg", "mp4")
    print(mp4_video)


if __name__ == "__main__":
    main()