"""VoxBridge demo backend. Requires OPENAI_API_KEY and: pip install flask openai"""
import os, base64, tempfile
from flask import Flask, request, jsonify
from openai import OpenAI
app = Flask(__name__)
client = OpenAI()

@app.post('/dub')
def dub():
    data=request.get_json(force=True)
    wav=base64.b64decode(data['audio'])
    language=data.get('language','Hindi')
    with tempfile.NamedTemporaryFile(suffix='.wav') as f:
        f.write(wav); f.flush()
        with open(f.name,'rb') as audio_file:
            transcript=client.audio.transcriptions.create(model='whisper-1', file=audio_file)
    source=transcript.text.strip()
    if not source: return jsonify({'audio':''})
    translated=client.chat.completions.create(model='gpt-4o-mini',messages=[
        {'role':'system','content':f'Translate spoken dialogue into natural conversational {language}. Preserve names and intent. Output only the translation.'},
        {'role':'user','content':source}],temperature=0.2).choices[0].message.content
    speech=client.audio.speech.create(model='tts-1',voice='nova',input=translated)
    encoded=base64.b64encode(speech.content).decode('ascii')
    return jsonify({'transcript':source,'translated':translated,'audio':encoded})

if __name__=='__main__':
    app.run(host='0.0.0.0',port=5050)
