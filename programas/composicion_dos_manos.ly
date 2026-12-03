\version "2.24.4"
\score {
  \new PianoStaff <<
    \new Staff = "canal1" {
      \clef treble
      \set Staff.midiInstrument = #"acoustic grand"
      \absolute {
        d'4 f'4 a'4 bes'4 a'4 g'4 f'4 r4
        e'4 g'4 bes'4 cis''4 d''4 cis''4 a'4 r4
        fis'4 g'4 a'4 bes'4 cis''4 d''4 e''4 d''4
        es''4 d''4 c''4 bes'4 a'4 g'4 fis'4 d'4
      }
    }
    \new Staff = "canal2" {
      \clef bass
      \set Staff.midiInstrument = #"acoustic bass"
      \absolute {
        d4 r4 a4 f4 d4 r4 a4 bes4
        g,4 r4 d4 bes4 a,4 r4 e4 cis4
        d4 r4 a4 fis4 a,4 r4 e4 a4
        c4 r4 g4 es4 a,4 r4 cis4 d4
      }
    }
  >>
  \layout { }
  \midi { \tempo 4 = 104 }
}
