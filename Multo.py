import time
import sys

def play_multo_cup_of_joe():
    # Struktur lirik berdasarkan teks dari Genius yang kamu kirim
    song_data = [
        ("[Verse 1]", 0.5),
        ("Humingang malalim, pumikit na muna", 2.0),
        ("At baka sakaling namamalikmata lang", 2.0),
        ("Ba't nababahala? 'Di ba't ako'y mag-isa?", 2.0),
        ("Kala ko'y payapa, boses mo'y tumatawag pa", 3.0),
        
        ("\n[Pre-Chorus]", 0.5),
        ("Binaon naman na ang lahat", 2.0),
        ("Tinakpan naman na 'king sugat", 2.0),
        ("Ngunit ba't ba andito pa rin?", 2.0),
        ("Hirap na 'kong intindihin", 3.0),

        ("\n[Verse 2]", 0.5),
        ("Tanging panalangin, lubayan na sana", 2.0),
        ("Dahil sa bawat tingin, mukha mo'y nakikita", 2.0),
        ("Kahit sa'n man mapunta ay anino mo'y kumakapit sa'king kamay", 2.5),
        ("Ako ay dahan-dahang nililibing nang buhay pa", 3.0),

        ("\n[Chorus]", 0.5),
        ("Hindi na makalaya, dinadalaw mo 'ko bawat gabi", 2.5),
        ("Wala mang nakikita, haplos mo'y ramdam pa rin sa dilim", 2.5),
        ("Hindi na na-nanaginip, hindi na ma-makagising", 2.5),
        ("Pasindi na ng ilaw", 2.0),
        ("Minumulto na 'ko ng damdamin ko, ng damdamin ko", 4.0),

        ("\n[Post-Chorus]", 0.5),
        ("Hindi mo ba ako lilisanin?", 2.0),
        ("Hindi pa ba sapat pagpapahirap sa 'kin?", 2.0),
        ("Hindi na ba ma-mamamayapa?", 2.0),
        ("Hindi na ba ma-mamamayapa?", 4.0),
    ]

    print("--- 🎵 Playing: Multo - Cup of Joe (Album: Silakbo) 🎵 ---\n")

    for line, pause in song_data:
        for char in line:
            sys.stdout.write(char)
            sys.stdout.flush()
            # Kecepatan mengetik sedikit lebih lambat untuk bagian emosional
            time.sleep(0.05)
        
        print()
        time.sleep(pause)

if __name__ == "__main__":
    try:
        play_multo_cup_of_joe()
    except KeyboardInterrupt:
        print("\n\nStopped.")