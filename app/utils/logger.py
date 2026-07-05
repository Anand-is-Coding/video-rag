class PipelineLogger:

    @staticmethod
    def title(title):

        print("\n" + "=" * 80, flush=True)

        print(title, flush=True)

        print("=" * 80, flush=True)


    @staticmethod
    def success(message):

        print(f"✅ {message}", flush=True)


    @staticmethod
    def error(message):

        print(f"❌ {message}", flush=True)


    @staticmethod
    def info(message):

        print(f"ℹ️ {message}", flush=True)
