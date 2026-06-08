import json
import zipfile
import io
import hashlib
import struct
import math

def make_wav(frequency_sequence, duration=0.5, sample_rate=11025):
    num_samples = int(sample_rate * duration)
    data = bytearray()
    
    for i in range(num_samples):
        t = i / sample_rate
        # Find active frequency
        freq = 0
        for f, start, end in frequency_sequence:
            if start <= t < end:
                freq = f
                break
        if freq > 0:
            # Simple sine wave with decay
            val = int(127 + 100 * math.sin(2 * math.pi * freq * t) * (1.0 - t/duration))
        else:
            val = 127
        data.append(val)
        
    # Build WAV header (8-bit mono PCM)
    header = bytearray(44)
    struct.pack_into('<4sI4s4sIHHIIHH4sI', header, 0,
                     b'RIFF', 36 + len(data), b'WAVE', b'fmt ', 16,
                     1, 1, sample_rate, sample_rate, 1, 8, b'data', len(data))
    return header + data

def generate_sb3():
    # 1. Create Stage costume (light blue SVG background)
    stage_svg = '<svg version="1.1" width="480" height="360" viewBox="0 0 480 360" xmlns="http://www.w3.org/2000/svg"><rect width="480" height="360" fill="#bae6fd"/></svg>'
    stage_asset_id = hashlib.md5(stage_svg.encode('utf-8')).hexdigest()
    stage_md5 = f"{stage_asset_id}.svg"

    # 2. Create Sprite costume (a cute simple panda SVG)
    panda_svg = '''<svg version="1.1" width="100" height="110" viewBox="0 0 100 110" xmlns="http://www.w3.org/2000/svg">
      <!-- Ears -->
      <circle cx="25" cy="25" r="12" fill="#2d3748" />
      <circle cx="75" cy="25" r="12" fill="#2d3748" />
      <circle cx="25" cy="25" r="6" fill="#1a202c" />
      <circle cx="75" cy="25" r="6" fill="#1a202c" />
      <!-- Head -->
      <circle cx="50" cy="55" r="35" fill="#f7fafc" stroke="#2d3748" stroke-width="3" />
      <!-- Eyes background (patches) -->
      <ellipse cx="38" cy="50" rx="10" ry="12" fill="#2d3748" transform="rotate(-15 38 50)" />
      <ellipse cx="62" cy="50" rx="10" ry="12" fill="#2d3748" transform="rotate(15 62 50)" />
      <!-- Eye pupils -->
      <circle cx="40" cy="48" r="4" fill="#ffffff" />
      <circle cx="40" cy="48" r="1.5" fill="#000000" />
      <circle cx="60" cy="48" r="4" fill="#ffffff" />
      <circle cx="60" cy="48" r="1.5" fill="#000000" />
      <!-- Nose -->
      <polygon points="45,62 55,62 50,67" fill="#2d3748" />
      <!-- Mouth -->
      <path d="M46,72 Q50,75 54,72" fill="none" stroke="#2d3748" stroke-width="2" stroke-linecap="round" />
      <!-- Cheeks -->
      <circle cx="22" cy="62" r="5" fill="#fed7d7" opacity="0.6" />
      <circle cx="78" cy="62" r="5" fill="#fed7d7" opacity="0.6" />
    </svg>'''
    panda_asset_id = hashlib.md5(panda_svg.encode('utf-8')).hexdigest()
    panda_md5 = f"{panda_asset_id}.svg"

    # 3. Create Sounds
    onay_wav = make_wav([(523.25, 0, 0.15), (659.25, 0.15, 0.45)], duration=0.45)
    onay_asset_id = hashlib.md5(onay_wav).hexdigest()
    onay_md5 = f"{onay_asset_id}.wav"

    hata_wav = make_wav([(130.0, 0, 0.35)], duration=0.35)
    hata_asset_id = hashlib.md5(hata_wav).hexdigest()
    hata_md5 = f"{hata_asset_id}.wav"

    # 4. Create project.json
    project_data = {
        "targets": [
            {
                "isStage": True,
                "name": "Stage",
                # MOVE ALL VARIABLES TO STAGE (GLOBAL VARIABLES)
                "variables": {
                    "var_kenarA": ["kenarA", 5],
                    "var_kenarB": ["kenarB", 4],
                    "var_kenarC": ["kenarC", 3],
                    "var_max_side": ["max_side", 0],
                    "var_scale": ["scale", 0],
                    "var_temp1": ["temp1", 0],
                    "var_angle_B": ["angle_B", 0],
                    "var_end_x": ["end_x", 0]
                },
                "lists": {},
                "broadcasts": {},
                "blocks": {},
                "comments": {},
                "currentCostume": 0,
                "costumes": [
                    {
                        "name": "backdrop1",
                        "bitmapResolution": 1,
                        "dataFormat": "svg",
                        "assetId": stage_asset_id,
                        "md5ext": stage_md5,
                        "rotationCenterX": 240,
                        "rotationCenterY": 180
                    }
                ],
                "sounds": [],
                "volume": 100,
                "layerOrder": 0,
                "tempo": 60,
                "videoState": "on",
                "videoTransparency": 50,
                "textToSpeechLanguage": None
            },
            {
                "isStage": False,
                "name": "Panda",
                "variables": {}, # EMPTY IN SPRITE TARGET
                "lists": {},
                "broadcasts": {},
                "blocks": {
                    "when_green_flag": {
                        "opcode": "event_whenflagclicked",
                        "next": "set_a",
                        "parent": None,
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": True,
                        "x": 100,
                        "y": 50
                    },
                    "set_a": {
                        "opcode": "data_setvariableto",
                        "next": "set_b",
                        "parent": "when_green_flag",
                        "inputs": {
                            "VALUE": [1, [10, "5"]]
                        },
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "set_b": {
                        "opcode": "data_setvariableto",
                        "next": "set_c",
                        "parent": "set_a",
                        "inputs": {
                            "VALUE": [1, [10, "4"]]
                        },
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "set_c": {
                        "opcode": "data_setvariableto",
                        "next": "forever_loop",
                        "parent": "set_b",
                        "inputs": {
                            "VALUE": [1, [10, "3"]]
                        },
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "forever_loop": {
                        "opcode": "control_forever",
                        "next": None,
                        "parent": "set_c",
                        "inputs": {
                            "SUBSTACK": [2, "ask_which"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "ask_which": {
                        "opcode": "sensing_askandwait",
                        "next": "if_a",
                        "parent": "forever_loop",
                        "inputs": {
                            "QUESTION": [1, [10, "Hangi kenarı değiştirmek istersin? (A, B, C)"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "if_a": {
                        "opcode": "control_if",
                        "next": "if_b",
                        "parent": "ask_which",
                        "inputs": {
                            "CONDITION": [2, "eq_a"],
                            "SUBSTACK": [2, "ask_val_a"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "eq_a": {
                        "opcode": "operator_equals",
                        "next": None,
                        "parent": "if_a",
                        "inputs": {
                            "OPERAND1": [3, "answer_block_1", [10, ""]],
                            "OPERAND2": [1, [10, "A"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "answer_block_1": {
                        "opcode": "sensing_answer",
                        "next": None,
                        "parent": "eq_a",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "ask_val_a": {
                        "opcode": "sensing_askandwait",
                        "next": "change_a",
                        "parent": "if_a",
                        "inputs": {
                            "QUESTION": [1, [10, "Kaç eklemek istersin?"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "change_a": {
                        "opcode": "data_changevariableby",
                        "next": None,
                        "parent": "ask_val_a",
                        "inputs": {
                            "VALUE": [3, "answer_block_2", [10, "1"]]
                        },
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "answer_block_2": {
                        "opcode": "sensing_answer",
                        "next": None,
                        "parent": "change_a",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "if_b": {
                        "opcode": "control_if",
                        "next": "if_c",
                        "parent": "if_a",
                        "inputs": {
                            "CONDITION": [2, "eq_b"],
                            "SUBSTACK": [2, "ask_val_b"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "eq_b": {
                        "opcode": "operator_equals",
                        "next": None,
                        "parent": "if_b",
                        "inputs": {
                            "OPERAND1": [3, "answer_block_3", [10, ""]],
                            "OPERAND2": [1, [10, "B"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "answer_block_3": {
                        "opcode": "sensing_answer",
                        "next": None,
                        "parent": "eq_b",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "ask_val_b": {
                        "opcode": "sensing_askandwait",
                        "next": "change_b",
                        "parent": "if_b",
                        "inputs": {
                            "QUESTION": [1, [10, "Kaç eklemek istersin?"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "change_b": {
                        "opcode": "data_changevariableby",
                        "next": None,
                        "parent": "ask_val_b",
                        "inputs": {
                            "VALUE": [3, "answer_block_4", [10, "1"]]
                        },
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "answer_block_4": {
                        "opcode": "sensing_answer",
                        "next": None,
                        "parent": "change_b",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "if_c": {
                        "opcode": "control_if",
                        "next": "call_check",
                        "parent": "if_b",
                        "inputs": {
                            "CONDITION": [2, "eq_c"],
                            "SUBSTACK": [2, "ask_val_c"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "eq_c": {
                        "opcode": "operator_equals",
                        "next": None,
                        "parent": "if_c",
                        "inputs": {
                            "OPERAND1": [3, "answer_block_5", [10, ""]],
                            "OPERAND2": [1, [10, "C"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "answer_block_5": {
                        "opcode": "sensing_answer",
                        "next": None,
                        "parent": "eq_c",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "ask_val_c": {
                        "opcode": "sensing_askandwait",
                        "next": "change_c",
                        "parent": "if_c",
                        "inputs": {
                            "QUESTION": [1, [10, "Kaç eklemek istersin?"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "change_c": {
                        "opcode": "data_changevariableby",
                        "next": None,
                        "parent": "ask_val_c",
                        "inputs": {
                            "VALUE": [3, "answer_block_6", [10, "1"]]
                        },
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "answer_block_6": {
                        "opcode": "sensing_answer",
                        "next": None,
                        "parent": "change_c",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "call_check": {
                        "opcode": "procedures_call",
                        "next": None,
                        "parent": "if_c",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False,
                        "mutation": {
                            "tagName": "mutation",
                            "children": [],
                            "proccode": "Üçgen_Kontrol",
                            "argumentids": "[]",
                            "warp": "false"
                        }
                    },
                    
                    # Custom block definition
                    "def_check": {
                        "opcode": "procedures_definition",
                        "next": "pen_clear_block",
                        "parent": None,
                        "inputs": {
                            "custom_block": [1, "proto_check"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": True,
                        "x": 600,
                        "y": 50
                    },
                    "proto_check": {
                        "opcode": "procedures_prototype",
                        "next": None,
                        "parent": "def_check",
                        "inputs": {},
                        "fields": {},
                        "shadow": True,
                        "topLevel": False,
                        "mutation": {
                            "tagName": "mutation",
                            "children": [],
                            "proccode": "Üçgen_Kontrol",
                            "argumentids": "[]",
                            "argumentnames": "[]",
                            "argumentdefaults": "[]",
                            "warp": "false"
                        }
                    },
                    
                    # 1. Clear screen
                    "pen_clear_block": {
                        "opcode": "pen_clear",
                        "next": "set_max_init",
                        "parent": "def_check",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # 2. Find max_side to scale drawings properly
                    # max_side = kenarA
                    "set_max_init": {
                        "opcode": "data_setvariableto",
                        "next": "if_b_gt",
                        "parent": "pen_clear_block",
                        "inputs": {
                            "VALUE": [3, "var_a_ref_max", [10, "0"]]
                        },
                        "fields": {
                            "VARIABLE": ["max_side", "var_max_side"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref_max": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "set_max_init",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    # if B > max_side: max_side = B
                    "if_b_gt": {
                        "opcode": "control_if",
                        "next": "if_c_gt",
                        "parent": "set_max_init",
                        "inputs": {
                            "CONDITION": [2, "b_gt_max"],
                            "SUBSTACK": [2, "set_max_b"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "b_gt_max": {
                        "opcode": "operator_gt",
                        "next": None,
                        "parent": "if_b_gt",
                        "inputs": {
                            "OPERAND1": [3, "var_b_ref_max1", [10, ""]],
                            "OPERAND2": [3, "var_max_ref1", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref_max1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "b_gt_max",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_max_ref1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "b_gt_max",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["max_side", "var_max_side"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "set_max_b": {
                        "opcode": "data_setvariableto",
                        "next": None,
                        "parent": "if_b_gt",
                        "inputs": {
                            "VALUE": [3, "var_b_ref_max2", [10, "0"]]
                        },
                        "fields": {
                            "VARIABLE": ["max_side", "var_max_side"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref_max2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "set_max_b",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # if C > max_side: max_side = C
                    "if_c_gt": {
                        "opcode": "control_if",
                        "next": "set_scale_block",
                        "parent": "if_b_gt",
                        "inputs": {
                            "CONDITION": [2, "c_gt_max"],
                            "SUBSTACK": [2, "set_max_c"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "c_gt_max": {
                        "opcode": "operator_gt",
                        "next": None,
                        "parent": "if_c_gt",
                        "inputs": {
                            "OPERAND1": [3, "var_c_ref_max1", [10, ""]],
                            "OPERAND2": [3, "var_max_ref2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_max1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "c_gt_max",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_max_ref2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "c_gt_max",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["max_side", "var_max_side"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "set_max_c": {
                        "opcode": "data_setvariableto",
                        "next": None,
                        "parent": "if_c_gt",
                        "inputs": {
                            "VALUE": [3, "var_c_ref_max2", [10, "0"]]
                        },
                        "fields": {
                            "VARIABLE": ["max_side", "var_max_side"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_max2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "set_max_c",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # scale = 150 / max_side
                    "set_scale_block": {
                        "opcode": "data_setvariableto",
                        "next": "if_else_check",
                        "parent": "if_c_gt",
                        "inputs": {
                            "VALUE": [3, "div_scale", [10, ""]]
                        },
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "div_scale": {
                        "opcode": "operator_divide",
                        "next": None,
                        "parent": "set_scale_block",
                        "inputs": {
                            "NUM1": [1, [10, "150"]],
                            "NUM2": [3, "var_max_ref3", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_max_ref3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "div_scale",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["max_side", "var_max_side"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Main logic if-else
                    "if_else_check": {
                        "opcode": "control_if_else",
                        "next": None,
                        "parent": "set_scale_block",
                        "inputs": {
                            "CONDITION": [2, "and_all"],
                            "SUBSTACK": [2, "pen_color_green"],
                            "SUBSTACK2": [2, "pen_color_red"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # SUBSTACK 1: SUCCESS DRAWING
                    "pen_color_green": {
                        "opcode": "pen_setPenColorToColor",
                        "next": "pen_size_4",
                        "parent": "if_else_check",
                        "inputs": {
                            "COLOR": [1, [9, 4278255360]] # green
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_size_4": {
                        "opcode": "pen_setPenSizeTo",
                        "next": "go_to_start",
                        "parent": "pen_color_green",
                        "inputs": {
                            "SIZE": [1, [10, "4"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "go_to_start": {
                        "opcode": "motion_gotoxy",
                        "next": "point_90",
                        "parent": "pen_size_4",
                        "inputs": {
                            "X": [1, [10, "-120"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "point_90": {
                        "opcode": "motion_pointindirection",
                        "next": "pen_down_succ",
                        "parent": "go_to_start",
                        "inputs": {
                            "DIRECTION": [1, [10, "90"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_down_succ": {
                        "opcode": "pen_pendown",
                        "next": "move_c_succ",
                        "parent": "point_90",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "move_c_succ": {
                        "opcode": "motion_movesteps",
                        "next": "set_temp1_block",
                        "parent": "pen_down_succ",
                        "inputs": {
                            "STEPS": [3, "mul_c_scale", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "mul_c_scale": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "move_c_succ",
                        "inputs": {
                            "NUM1": [3, "var_c_ref_mul", [10, ""]],
                            "NUM2": [3, "var_scale_ref_mul1", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_mul": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_c_scale",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_scale_ref_mul1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_c_scale",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Math: temp1 = (a*a + c*c - b*b) / (2*a*c)
                    "set_temp1_block": {
                        "opcode": "data_setvariableto",
                        "next": "set_angle_B_block",
                        "parent": "move_c_succ",
                        "inputs": {
                            "VALUE": [3, "math_div_temp1", [10, ""]]
                        },
                        "fields": {
                            "VARIABLE": ["temp1", "var_temp1"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_div_temp1": {
                        "opcode": "operator_divide",
                        "next": None,
                        "parent": "set_temp1_block",
                        "inputs": {
                            "NUM1": [3, "math_num_temp1", [10, ""]],
                            "NUM2": [3, "math_den_temp1", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_num_temp1": {
                        "opcode": "operator_subtract",
                        "next": None,
                        "parent": "math_div_temp1",
                        "inputs": {
                            "NUM1": [3, "math_add_ac", [10, ""]],
                            "NUM2": [3, "math_bb", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_add_ac": {
                        "opcode": "operator_add",
                        "next": None,
                        "parent": "math_num_temp1",
                        "inputs": {
                            "NUM1": [3, "math_aa", [10, ""]],
                            "NUM2": [3, "math_cc", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_aa": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "math_add_ac",
                        "inputs": {
                            "NUM1": [3, "var_a_ref_math1", [10, ""]],
                            "NUM2": [3, "var_a_ref_math2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref_math1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_aa",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref_math2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_aa",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_cc": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "math_add_ac",
                        "inputs": {
                            "NUM1": [3, "var_c_ref_math1", [10, ""]],
                            "NUM2": [3, "var_c_ref_math2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_math1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_cc",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_math2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_cc",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_bb": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "math_num_temp1",
                        "inputs": {
                            "NUM1": [3, "var_b_ref_math1", [10, ""]],
                            "NUM2": [3, "var_b_ref_math2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref_math1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_bb",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref_math2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_bb",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Denom: 2 * a * c
                    "math_den_temp1": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "math_div_temp1",
                        "inputs": {
                            "NUM1": [1, [10, "2"]],
                            "NUM2": [3, "math_ac_mult", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "math_ac_mult": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "math_den_temp1",
                        "inputs": {
                            "NUM1": [3, "var_a_ref_math3", [10, ""]],
                            "NUM2": [3, "var_c_ref_math3", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref_math3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_ac_mult",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_math3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "math_ac_mult",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # angle_B = 180 - acos(temp1)
                    "set_angle_B_block": {
                        "opcode": "data_setvariableto",
                        "next": "turn_left_b",
                        "parent": "set_temp1_block",
                        "inputs": {
                            "VALUE": [3, "sub_angle_B", [10, ""]]
                        },
                        "fields": {
                            "VARIABLE": ["angle_B", "var_angle_B"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "sub_angle_B": {
                        "opcode": "operator_subtract",
                        "next": None,
                        "parent": "set_angle_B_block",
                        "inputs": {
                            "NUM1": [1, [10, "180"]],
                            "NUM2": [3, "acos_temp1", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "acos_temp1": {
                        "opcode": "operator_mathop",
                        "next": None,
                        "parent": "sub_angle_B",
                        "inputs": {
                            "NUM": [3, "var_temp1_ref", [10, ""]]
                        },
                        "fields": {
                            "OPERATOR": ["acos", None]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_temp1_ref": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "acos_temp1",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["temp1", "var_temp1"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # turn left angle_B
                    "turn_left_b": {
                        "opcode": "motion_turnleft",
                        "next": "move_a_succ",
                        "parent": "set_angle_B_block",
                        "inputs": {
                            "DEGREES": [3, "var_angle_B_ref", [10, "15"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_angle_B_ref": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "turn_left_b",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["angle_B", "var_angle_B"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # move A * scale
                    "move_a_succ": {
                        "opcode": "motion_movesteps",
                        "next": "go_to_start_end",
                        "parent": "turn_left_b",
                        "inputs": {
                            "STEPS": [3, "mul_a_scale", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "mul_a_scale": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "move_a_succ",
                        "inputs": {
                            "NUM1": [3, "var_a_ref_mul", [10, ""]],
                            "NUM2": [3, "var_scale_ref_mul2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref_mul": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_a_scale",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_scale_ref_mul2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_a_scale",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # go to start (closes triangle)
                    "go_to_start_end": {
                        "opcode": "motion_gotoxy",
                        "next": "pen_up_succ",
                        "parent": "move_a_succ",
                        "inputs": {
                            "X": [1, [10, "-120"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_up_succ": {
                        "opcode": "pen_penup",
                        "next": "go_to_home_succ",
                        "parent": "go_to_start_end",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "go_to_home_succ": {
                        "opcode": "motion_gotoxy",
                        "next": "point_90_succ",
                        "parent": "pen_up_succ",
                        "inputs": {
                            "X": [1, [10, "120"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "point_90_succ": {
                        "opcode": "motion_pointindirection",
                        "next": "play_sound_onay",
                        "parent": "go_to_home_succ",
                        "inputs": {
                            "DIRECTION": [1, [10, "90"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "play_sound_onay": {
                        "opcode": "sound_play",
                        "next": "say_yes",
                        "parent": "point_90_succ",
                        "inputs": {
                            "SOUND_MENU": [1, "menu_onay"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "menu_onay": {
                        "opcode": "sound_menu",
                        "next": None,
                        "parent": "play_sound_onay",
                        "inputs": {},
                        "fields": {
                            "SOUND_MENU": ["onay", None]
                        },
                        "shadow": True,
                        "topLevel": False
                    },
                    "say_yes": {
                        "opcode": "looks_sayforsecs",
                        "next": None,
                        "parent": "play_sound_onay",
                        "inputs": {
                            "MESSAGE": [1, [10, "Üçgen oluştu!"]],
                            "SECS": [1, [10, "2"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # SUBSTACK 2: FAILURE DRAWING (broken segments)
                    "pen_color_red": {
                        "opcode": "pen_setPenColorToColor",
                        "next": "pen_size_4_fail",
                        "parent": "if_else_check",
                        "inputs": {
                            "COLOR": [1, [9, 4294901760]] # red
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_size_4_fail": {
                        "opcode": "pen_setPenSizeTo",
                        "next": "go_to_start_fail",
                        "parent": "pen_color_red",
                        "inputs": {
                            "SIZE": [1, [10, "4"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "go_to_start_fail": {
                        "opcode": "motion_gotoxy",
                        "next": "point_90_fail",
                        "parent": "pen_size_4_fail",
                        "inputs": {
                            "X": [1, [10, "-120"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "point_90_fail": {
                        "opcode": "motion_pointindirection",
                        "next": "pen_down_fail",
                        "parent": "go_to_start_fail",
                        "inputs": {
                            "DIRECTION": [1, [10, "90"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_down_fail": {
                        "opcode": "pen_pendown",
                        "next": "move_c_fail",
                        "parent": "point_90_fail",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "move_c_fail": {
                        "opcode": "motion_movesteps",
                        "next": "pen_up_fail",
                        "parent": "pen_down_fail",
                        "inputs": {
                            "STEPS": [3, "mul_c_scale_fail", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "mul_c_scale_fail": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "move_c_fail",
                        "inputs": {
                            "NUM1": [3, "var_c_ref_mul_fail", [10, ""]],
                            "NUM2": [3, "var_scale_ref_mul_fail", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_mul_fail": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_c_scale_fail",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_scale_ref_mul_fail": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_c_scale_fail",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_up_fail": {
                        "opcode": "pen_penup",
                        "next": "go_to_start_left",
                        "parent": "move_c_fail",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Draw left side (Kenar B) starting at (-120, -50), angled 20 deg
                    "go_to_start_left": {
                        "opcode": "motion_gotoxy",
                        "next": "point_90_left",
                        "parent": "pen_up_fail",
                        "inputs": {
                            "X": [1, [10, "-120"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "point_90_left": {
                        "opcode": "motion_pointindirection",
                        "next": "turn_left_20",
                        "parent": "go_to_start_left",
                        "inputs": {
                            "DIRECTION": [1, [10, "90"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "turn_left_20": {
                        "opcode": "motion_turnleft",
                        "next": "pen_color_orange_left",
                        "parent": "point_90_left",
                        "inputs": {
                            "DEGREES": [1, [10, "20"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_color_orange_left": {
                        "opcode": "pen_setPenColorToColor",
                        "next": "pen_down_left",
                        "parent": "turn_left_20",
                        "inputs": {
                            "COLOR": [1, [9, 4294944000]] # orange
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_down_left": {
                        "opcode": "pen_pendown",
                        "next": "move_b_left",
                        "parent": "pen_color_orange_left",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "move_b_left": {
                        "opcode": "motion_movesteps",
                        "next": "pen_up_left",
                        "parent": "pen_down_left",
                        "inputs": {
                            "STEPS": [3, "mul_b_scale_fail", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "mul_b_scale_fail": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "move_b_left",
                        "inputs": {
                            "NUM1": [3, "var_b_ref_mul_fail", [10, ""]],
                            "NUM2": [3, "var_scale_ref_mul_fail3", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref_mul_fail": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_b_scale_fail",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_scale_ref_mul_fail3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_b_scale_fail",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_up_left": {
                        "opcode": "pen_penup",
                        "next": "set_end_x_block",
                        "parent": "move_b_left",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Draw right side (Kenar A) starting at end_x = -120 + C * scale
                    "set_end_x_block": {
                        "opcode": "data_setvariableto",
                        "next": "go_to_end_right",
                        "parent": "pen_up_left",
                        "inputs": {
                            "VALUE": [3, "add_start_c", [10, ""]]
                        },
                        "fields": {
                            "VARIABLE": ["end_x", "var_end_x"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "add_start_c": {
                        "opcode": "operator_add",
                        "next": None,
                        "parent": "set_end_x_block",
                        "inputs": {
                            "NUM1": [1, [10, "-120"]],
                            "NUM2": [3, "mul_c_scale_fail2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "mul_c_scale_fail2": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "add_start_c",
                        "inputs": {
                            "NUM1": [3, "var_c_ref_mul_fail2", [10, ""]],
                            "NUM2": [3, "var_scale_ref_mul_fail4", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref_mul_fail2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_c_scale_fail2",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_scale_ref_mul_fail4": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_c_scale_fail2",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    "go_to_end_right": {
                        "opcode": "motion_gotoxy",
                        "next": "point_90_right",
                        "parent": "set_end_x_block",
                        "inputs": {
                            "X": [3, "var_end_x_ref", [10, "0"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_end_x_ref": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "go_to_end_right",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["end_x", "var_end_x"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "point_90_right": {
                        "opcode": "motion_pointindirection",
                        "next": "turn_left_160",
                        "parent": "go_to_end_right",
                        "inputs": {
                            "DIRECTION": [1, [10, "90"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "turn_left_160": {
                        "opcode": "motion_turnleft",
                        "next": "pen_down_right",
                        "parent": "point_90_right",
                        "inputs": {
                            "DEGREES": [1, [10, "160"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_down_right": {
                        "opcode": "pen_pendown",
                        "next": "move_a_right",
                        "parent": "turn_left_160",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "move_a_right": {
                        "opcode": "motion_movesteps",
                        "next": "pen_up_right",
                        "parent": "pen_down_right",
                        "inputs": {
                            "STEPS": [3, "mul_a_scale_fail3", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "mul_a_scale_fail3": {
                        "opcode": "operator_multiply",
                        "next": None,
                        "parent": "move_a_right",
                        "inputs": {
                            "NUM1": [3, "var_a_ref_mul_fail3", [10, ""]],
                            "NUM2": [3, "var_scale_ref_mul_fail5", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref_mul_fail3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_a_scale_fail3",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_scale_ref_mul_fail5": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "mul_a_scale_fail3",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["scale", "var_scale"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "pen_up_right": {
                        "opcode": "pen_penup",
                        "next": "go_to_home_fail",
                        "parent": "move_a_right",
                        "inputs": {},
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Go home and play sound
                    "go_to_home_fail": {
                        "opcode": "motion_gotoxy",
                        "next": "point_90_home_fail",
                        "parent": "pen_up_right",
                        "inputs": {
                            "X": [1, [10, "120"]],
                            "Y": [1, [10, "-50"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "point_90_home_fail": {
                        "opcode": "motion_pointindirection",
                        "next": "play_sound_hata",
                        "parent": "go_to_home_fail",
                        "inputs": {
                            "DIRECTION": [1, [10, "90"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "play_sound_hata": {
                        "opcode": "sound_play",
                        "next": "say_no",
                        "parent": "point_90_home_fail",
                        "inputs": {
                            "SOUND_MENU": [1, "menu_hata"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "menu_hata": {
                        "opcode": "sound_menu",
                        "next": None,
                        "parent": "play_sound_hata",
                        "inputs": {},
                        "fields": {
                            "SOUND_MENU": ["hata", None]
                        },
                        "shadow": True,
                        "topLevel": False
                    },
                    "say_no": {
                        "opcode": "looks_sayforsecs",
                        "next": None,
                        "parent": "play_sound_hata",
                        "inputs": {
                            "MESSAGE": [1, [10, "Üçgen oluşmaz! Sayıları değiştir."]],
                            "SECS": [1, [10, "2"]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    
                    # Logic: (A+B > C) ve (A+C > B) ve (B+C > A)
                    "and_all": {
                        "opcode": "operator_and",
                        "next": None,
                        "parent": "if_else_check",
                        "inputs": {
                            "OPERAND1": [2, "and_1"],
                            "OPERAND2": [2, "cond_3"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "and_1": {
                        "opcode": "operator_and",
                        "next": None,
                        "parent": "and_all",
                        "inputs": {
                            "OPERAND1": [2, "cond_1"],
                            "OPERAND2": [2, "cond_2"]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "cond_1": {
                        "opcode": "operator_gt",
                        "next": None,
                        "parent": "and_1",
                        "inputs": {
                            "OPERAND1": [3, "add_ab", [10, ""]],
                            "OPERAND2": [3, "var_c_ref", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "add_ab": {
                        "opcode": "operator_add",
                        "next": None,
                        "parent": "cond_1",
                        "inputs": {
                            "NUM1": [3, "var_a_ref1", [10, ""]],
                            "NUM2": [3, "var_b_ref1", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "add_ab",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref1": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "add_ab",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "cond_1",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "cond_2": {
                        "opcode": "operator_gt",
                        "next": None,
                        "parent": "and_1",
                        "inputs": {
                            "OPERAND1": [3, "add_ac", [10, ""]],
                            "OPERAND2": [3, "var_b_ref2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "add_ac": {
                        "opcode": "operator_add",
                        "next": None,
                        "parent": "cond_2",
                        "inputs": {
                            "NUM1": [3, "var_a_ref2", [10, ""]],
                            "NUM2": [3, "var_c_ref2", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "add_ac",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "add_ac",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref2": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "cond_2",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "cond_3": {
                        "opcode": "operator_gt",
                        "next": None,
                        "parent": "and_all",
                        "inputs": {
                            "OPERAND1": [3, "add_bc", [10, ""]],
                            "OPERAND2": [3, "var_a_ref3", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "add_bc": {
                        "opcode": "operator_add",
                        "next": None,
                        "parent": "cond_3",
                        "inputs": {
                            "NUM1": [3, "var_b_ref3", [10, ""]],
                            "NUM2": [3, "var_c_ref3", [10, ""]]
                        },
                        "fields": {},
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_b_ref3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "add_bc",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarB", "var_kenarB"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_c_ref3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "add_bc",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarC", "var_kenarC"]
                        },
                        "shadow": False,
                        "topLevel": False
                    },
                    "var_a_ref3": {
                        "opcode": "data_variable",
                        "next": None,
                        "parent": "cond_3",
                        "inputs": {},
                        "fields": {
                            "VARIABLE": ["kenarA", "var_kenarA"]
                        },
                        "shadow": False,
                        "topLevel": False
                    }
                },
                "comments": {},
                "currentCostume": 0,
                "costumes": [
                    {
                        "name": "panda1",
                        "bitmapResolution": 1,
                        "dataFormat": "svg",
                        "assetId": panda_asset_id,
                        "md5ext": panda_md5,
                        "rotationCenterX": 50,
                        "rotationCenterY": 55
                    }
                ],
                "sounds": [
                    {
                        "name": "onay",
                        "assetId": onay_asset_id,
                        "dataFormat": "wav",
                        "format": "",
                        "rate": 11025,
                        "sampleCount": len(onay_wav) - 44,
                        "md5ext": onay_md5
                    },
                    {
                        "name": "hata",
                        "assetId": hata_asset_id,
                        "dataFormat": "wav",
                        "format": "",
                        "rate": 11025,
                        "sampleCount": len(hata_wav) - 44,
                        "md5ext": hata_md5
                    }
                ],
                "volume": 100,
                "layerOrder": 1,
                "visible": True,
                "x": 120,
                "y": -50,
                "size": 75,
                "direction": 90,
                "draggable": False,
                "rotationStyle": "don't rotate"
            }
        ],
        "monitors": [
            {
                "id": "var_kenarA",
                "mode": "default",
                "opcode": "data_variable",
                "params": {
                    "VARIABLE": "kenarA"
                },
                "spriteName": None,
                "value": 5,
                "width": 0,
                "height": 0,
                "x": 10,
                "y": 10,
                "visible": True,
                "sliderMin": 0,
                "sliderMax": 100,
                "isDiscrete": True
            },
            {
                "id": "var_kenarB",
                "mode": "default",
                "opcode": "data_variable",
                "params": {
                    "VARIABLE": "kenarB"
                },
                "spriteName": None,
                "value": 4,
                "width": 0,
                "height": 0,
                "x": 10,
                "y": 35,
                "visible": True,
                "sliderMin": 0,
                "sliderMax": 100,
                "isDiscrete": True
            },
            {
                "id": "var_kenarC",
                "mode": "default",
                "opcode": "data_variable",
                "params": {
                    "VARIABLE": "kenarC"
                },
                "spriteName": None,
                "value": 3,
                "width": 0,
                "height": 0,
                "x": 10,
                "y": 60,
                "visible": True,
                "sliderMin": 0,
                "sliderMax": 100,
                "isDiscrete": True
            }
        ],
        "extensions": ["pen"],
        "meta": {
            "semver": "3.0.0",
            "vm": "0.2.0-prerelease.20190524101014",
            "agent": "Antigravity mBlock Generator"
        }
    }

    # Write ZIP contents to a buffer and save to triangle_simulation.sb3
    sb3_buffer = io.BytesIO()
    with zipfile.ZipFile(sb3_buffer, 'w', zipfile.ZIP_DEFLATED) as zf:
        # Write project.json
        zf.writestr('project.json', json.dumps(project_data, indent=2, ensure_ascii=False))
        # Write stage costume
        zf.writestr(stage_md5, stage_svg)
        # Write panda costume
        zf.writestr(panda_md5, panda_svg)
        # Write sounds
        zf.writestr(onay_md5, onay_wav)
        zf.writestr(hata_md5, hata_wav)
    
    # Save file to disk
    with open('triangle_simulation.sb3', 'wb') as f:
        f.write(sb3_buffer.getvalue())
    print("Successfully generated triangle_simulation.sb3 with global variables in Stage target!")

if __name__ == "__main__":
    generate_sb3()
