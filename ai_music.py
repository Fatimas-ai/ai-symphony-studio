# ==========================================================
# AI Symphony Studio
# ai_music.py
# PART 1
# ==========================================================

import random
import os

from midiutil import MIDIFile


class AIMusicGenerator:

    def __init__(self):

        self.output_folder = "output/music"

        os.makedirs(
            self.output_folder,
            exist_ok=True
        )

        self.scales = {

            "Happy": [

                60, 62, 64, 65,
                67, 69, 71, 72

            ],

            "Sad": [

                60, 62, 63, 65,
                67, 68, 70, 72

            ],

            "Relax": [

                60, 62, 64,
                67, 69, 72

            ],

            "Epic": [

                48, 52, 55,
                60, 64, 67, 72

            ],

            "Horror": [

                60, 61, 64,
                66, 69, 70

            ]

        }

        self.instruments = {

            "Piano":0,

            "Guitar":24,

            "Violin":40,

            "Flute":73,

            "Organ":19

        }

        self.note_lengths = [

            0.25,

            0.5,

            1,

            1.5

        ]
    # ==========================================================
    # Generate AI Melody
    # ==========================================================

    def generate_music(

        self,

        mood="Happy",

        instrument="Piano",

        tempo=120,

        total_notes=50

    ):

        midi = MIDIFile(1)

        track = 0

        channel = 0

        time = 0

        midi.addTempo(

            track,

            time,

            tempo

        )

        program = self.instruments.get(

            instrument,

            0

        )

        midi.addProgramChange(

            track,

            channel,

            0,

            program

        )

        scale = self.scales.get(

            mood,

            self.scales["Happy"]

        )

        previous_note = random.choice(scale)

        for i in range(total_notes):

            if random.random() < 0.75:

                index = scale.index(previous_note)

                movement = random.choice(

                    [

                        -2,

                        -1,

                        0,

                        1,

                        2

                    ]

                )

                new_index = index + movement

                if new_index < 0:

                    new_index = 0

                if new_index >= len(scale):

                    new_index = len(scale) - 1

                pitch = scale[new_index]

            else:

                pitch = random.choice(scale)

            duration = random.choice(

                self.note_lengths

            )

            volume = random.randint(

                75,

                120

            )

            midi.addNote(

                track,

                channel,

                pitch,

                time,

                duration,

                volume

            )

            previous_note = pitch

            time += duration
        # ==========================================================
        # Save MIDI File
        # ==========================================================

        filename = os.path.join(
            self.output_folder,
            "generated_music.mid"
        )

        with open(filename, "wb") as output_file:

            midi.writeFile(output_file)

        return filename

    # ==========================================================
    # Available Moods
    # ==========================================================

    def get_moods(self):

        return list(self.scales.keys())

    # ==========================================================
    # Available Instruments
    # ==========================================================

    def get_instruments(self):

        return list(self.instruments.keys())