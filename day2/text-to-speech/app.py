from gtts import gTTS

prompt="Hello, how are you doing today? I hope you're having a great day!"

tts=gTTS(f"{prompt}", lang="en")
tts.save("output.mp3")