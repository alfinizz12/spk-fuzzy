import skfuzzy as fuzz
import numpy as np
from skfuzzy import control as ctrl
from matplotlib import pyplot as plt

# Definisi logika fuzzy
kelembaban = ctrl.Antecedent(np.arange(0, 101, 1), 'Kelembaban')
curah_hujan = ctrl.Antecedent(np.arange(0, 201, 1), 'Curah Hujan')
durasi = ctrl.Consequent(np.arange(0, 91, 1), 'Durasi')

kelembaban['kering'] = fuzz.trapmf(kelembaban.universe, [0, 0, 15, 30])
kelembaban['normal'] = fuzz.trimf(kelembaban.universe, [20, 50, 80])
kelembaban['basah'] = fuzz.trapmf(kelembaban.universe, [60, 85, 100, 100])

curah_hujan['rendah'] = fuzz.trapmf(curah_hujan.universe, [0, 0, 10, 30])
curah_hujan['normal'] = fuzz.trimf(curah_hujan.universe, [20, 60, 100])
curah_hujan['tinggi'] = fuzz.trapmf(curah_hujan.universe, [50, 100, 200, 200])

durasi['pendek'] = fuzz.trapmf(durasi.universe, [0, 0, 15, 30])
durasi['normal'] = fuzz.trimf(durasi.universe, [20, 40, 60])
durasi['panjang'] = fuzz.trapmf(durasi.universe, [50, 70, 90, 90])

# Aturan fuzzy
rule1 = ctrl.Rule(kelembaban['kering'] & curah_hujan['rendah'], durasi['panjang'])
rule2 = ctrl.Rule(kelembaban['kering'] & curah_hujan['normal'], durasi['panjang'])
rule3 = ctrl.Rule(kelembaban['kering'] & curah_hujan['tinggi'], durasi['normal'])
rule4 = ctrl.Rule(kelembaban['normal'] & curah_hujan['rendah'], durasi['normal'])
rule5 = ctrl.Rule(kelembaban['normal'] & curah_hujan['normal'], durasi['normal'])
rule6 = ctrl.Rule(kelembaban['normal'] & curah_hujan['tinggi'], durasi['pendek'])
rule7 = ctrl.Rule(kelembaban['basah'] & curah_hujan['rendah'], durasi['pendek'])
rule8 = ctrl.Rule(kelembaban['basah'] & curah_hujan['normal'], durasi['pendek'])
rule9 = ctrl.Rule(kelembaban['basah'] & curah_hujan['tinggi'], durasi['pendek'])

durasi_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6, rule7, rule8, rule9])
durasi_sim = ctrl.ControlSystemSimulation(durasi_ctrl)

def compute_irrigation(kelembaban_input, curah_hujan_input):
    """Fungsi untuk menghitung durasi irigasi berdasarkan input."""
    durasi_sim.input['Kelembaban'] = kelembaban_input
    durasi_sim.input['Curah Hujan'] = curah_hujan_input
    durasi_sim.compute()
    return durasi_sim.output['Durasi']

