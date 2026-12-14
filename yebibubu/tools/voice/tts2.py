# -*- coding: utf-8 -*-
# Supertonic 3 한국어 음성 합성 (onnxruntime 직접 실행)
import json, re, glob, unicodedata, numpy as np, onnxruntime as ort

D = glob.glob('/home/claude/voice_model/sherpa-onnx-supertonic-3-tts-int8-*')[0] + '/'
CFG = json.load(open(D + 'tts.json'))
SR = CFG['ae']['sample_rate']; BASE = CFG['ae']['base_chunk_size']; CC = CFG['ttl']['chunk_compress_factor']; LD = CFG['ttl']['latent_dim']
IDX = np.fromfile(D + 'unicode_indexer.bin', dtype=np.int32)
_b = open(D + 'voice.bin', 'rb').read()
N, A, B_, _, C, E = np.frombuffer(_b[:48], dtype=np.int64)
_v = np.frombuffer(_b[48:], dtype=np.float32)
TTL = _v[:N * A * B_].reshape(N, A, B_); DP = _v[N * A * B_:].reshape(N, C, E)
so = ort.SessionOptions(); so.intra_op_num_threads = 2
ses = {k: ort.InferenceSession(D + f'{k}.int8.onnx', so, providers=['CPUExecutionProvider']) for k in ('duration_predictor', 'text_encoder', 'vector_estimator', 'vocoder')}


def prep(t):
    for x, y in (('4471', '사사칠일'), ('30만 원', '삼십만 원'), ('200명', '이백 명'), ('3년', '삼 년'), ('숫자 1', '숫자 일'), ('3시', '세 시')):
        t = t.replace(x, y)
    t = unicodedata.normalize('NFKD', t)
    t = re.sub(r'[…]', '...', t).replace('“', '"').replace('”', '"').replace('‘', "'").replace('’', "'")
    t = re.sub(r'\s+', ' ', t).strip()
    if not re.search(r'[.!?;:,\'")\]}…]$', t): t += '.'
    return f'<ko>{t}</ko>'


def synth(text, sid=0, speed=1.0, steps=10, seed=1):
    s = prep(text); ids = np.array([[max(int(IDX[ord(c)]), 0) for c in s]], dtype=np.int64)
    tm = np.ones((1, 1, ids.shape[1]), np.float32)
    st_t = TTL[sid][None]; st_d = DP[sid][None]
    dur = ses['duration_predictor'].run(None, dict(text_ids=ids, style_dp=st_d, text_mask=tm))[0]
    dur = float(np.ravel(dur)[0]) / speed
    emb = ses['text_encoder'].run(None, dict(text_ids=ids, style_ttl=st_t, text_mask=tm))[0]
    n = int(np.ceil(dur * SR / (BASE * CC)))
    lat = np.random.default_rng(seed).standard_normal((1, LD * CC, n)).astype(np.float32)
    lm = np.ones((1, 1, n), np.float32)
    ts = np.array([steps], np.float32)
    for i in range(steps):
        lat = ses['vector_estimator'].run(None, dict(noisy_latent=lat, text_emb=emb, style_ttl=st_t, text_mask=tm, latent_mask=lm,
                                                     current_step=np.array([i], np.float32), total_step=ts))[0]
    w = np.ravel(ses['vocoder'].run(None, dict(latent=lat))[0])[:int(dur * SR)]
    return w.astype(np.float64)


if __name__ == '__main__':
    import sys, time
    from scipy.io import wavfile
    for sid in range(int(N)):
        t = time.time(); w = synth('새댁, 반찬 좀 해 봤어. 많이 먹어.', sid)
        # 기본 주파수 추정
        fr = w[len(w) // 3:len(w) // 3 + 8192] * np.hanning(8192); ac = np.correlate(fr, fr, 'full')[8191:]
        lo, hi = SR // 400, SR // 70; f0 = SR / (lo + np.argmax(ac[lo:hi]))
        wavfile.write(f'/home/claude/manga/vt{sid}.wav', SR, (w / np.abs(w).max() * 30000).astype(np.int16))
        print(sid, round(len(w) / SR, 2), round(time.time() - t, 1), 'f0', round(f0), 'rms', round(float(np.sqrt((w ** 2).mean())), 3), flush=True)
