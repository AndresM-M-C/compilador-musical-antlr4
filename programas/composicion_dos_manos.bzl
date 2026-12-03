### Composición propia a dos manos para la Actividad 2: Nocturno en Re Menor ###
### Incluye canales 1 y 2, clave de Sol y clave de Fa, silencios y alteraciones (# y b) ###

Main |:
    tempo 104

    canal 1                         ### Mano derecha ###
    clave "sol"
    instrumento "piano"
    (:) { D4 F4 A4 Bb4 }
    (:) { A4 G4 F4 }
    silencio
    (:) { E4 G4 Bb4 C#5 }
    (:) { D5 C#5 A4 }
    silencio
    (:) { F#4 G4 A4 Bb4 }
    (:) { C#5 D5 E5 D5 }
    (:) { Eb5 D5 C5 Bb4 }
    (:) { A4 G4 F#4 D4 }

    canal 2                         ### Mano izquierda ###
    clave "fa"
    instrumento "bajo"
    PatronBajo D3 A3 F3
    PatronBajo D3 A3 Bb3
    PatronBajo G2 D3 Bb3
    PatronBajo A2 E3 C#3
    PatronBajo D3 A3 F#3
    PatronBajo A2 E3 A3
    PatronBajo C3 G3 Eb3
    PatronBajo A2 C#3 D3
:|

PatronBajo a b c |:
    (:) a
    silencio
    (:) b
    (:) c
:|
