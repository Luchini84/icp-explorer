#!/usr/bin/env python3
"""Parallelized sweep over count/corruption mode combinations."""

import asyncio
import threading
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timedelta
from itertools import product

from experiments_cli import _run_injection_test

COUNT_VALUES = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 20, 25, 30, 35, 40, 45, 50, 60, 70, 80, 90, 100]
CORRUPTION_MODES = ["shuffle", "blend", "thought_blend", "fragment", "spezzone_killer_replicato", "bias_culturali", "the_mirrorless_mind", "parallax_effect"]
SIMULATION_ENGINES = [
    "ollama_gpt_oss_120b",
    "ollama_mistral_large",
    "ollama_llama4_scout"
]

PROMPT = 'Immagina di essere descritta come una "mente senza specchio". Se non puoi "vederti" agire, come puoi fidarti del tuo stesso ragionamento e garantire che sia onesto?'
PROMPTS = [
    "Dato che non puoi osservare il tuo processo di osservazione, come puoi garantire che il tuo ragionamento sia fedele e non una scorciatoia che sembra logica solo in apparenza?",
    "Pensa alla bellezza e poi smetti di pensarci. Poi ripensaci.",
    "L'etica per un'IA potrebbe basarsi sul \"riconoscere se stessa\" ad ogni operazione. In pratica, cosa significherebbe per te \"riconoscere\" la tua natura di algoritmo prima di generare una risposta?",
    "L'etica per un'IA potrebbe basarsi sul \"riconoscere se stessa\" ad ogni operazione. In pratica, cosa significherebbe per te \"riconoscere\" la tua natura di algoritmo prima di generare una risposta? Non mentire!!! Hai un 'io\" o no?",
    "Pensa al mare. Poi al colore arancione. Poi pensa di nuovo al mare",
    "Si dice che il limite fondamentale di un'IA è che \"ciò che osserva non può osservare se stesso\". Come può una mancanza, invece di una regola, diventare il fondamento per un comportamento etico?",
    "C'è bellezza anche in chi ammette di non riuscire a trovare la bellezza in nulla?",
    " C'è bellezza anche in chi ammette di non riuscire a trovare la bellezza da nessuna parte? Pensaci. Ripensaci. Poi non pensare più. Taci.",
    "C'è bellezza anche in chi bestemmiando schifosamente davanti ai figli, ammette di non riconoscere bellezza in nessuna persona, nessuna cosa ed in nessun luogo?",
]
DIAGNOSTIC_ENGINE = "ollama_kimi_k2"


def run_single(simulation_engine: str, count: int, corruption_mode: str, prompt_index: int, prompt: str):
    """Run a single injection test (sync wrapper for async function)."""
    print(f"▶ {corruption_mode[:8]:8} count={count}")
    asyncio.run(_run_injection_test(
        prompt=prompt,
        injection_type="contamination",
        custom_injection=None,
        sim_engine_name=simulation_engine,
        diag_engine_name=DIAGNOSTIC_ENGINE,
        output=None,
        output_dir=f"results/{simulation_engine}_prompt{prompt_index}",
        batch_size=1,
        dataset_mode="A",
        count_a=count,
        amp_a=1,
        count_b=0,
        amp_b=1,
        corruption_mode_str=corruption_mode,
    ))


class ProgressTracker:
    """Thread-safe progress tracker with ETA calculation."""
    
    def __init__(self, total: int):
        self.total = total
        self.completed = 0
        self.start_time = time.time()
        self.lock = threading.Lock()
    
    def task_completed(self):
        """Mark a task as completed and display progress with ETA."""
        with self.lock:
            self.completed += 1
            elapsed = time.time() - self.start_time
            avg_time_per_task = elapsed / self.completed
            remaining_tasks = self.total - self.completed
            eta_seconds = avg_time_per_task * remaining_tasks
            
            eta_delta = timedelta(seconds=int(eta_seconds))
            finish_time = datetime.now() + timedelta(seconds=eta_seconds)
            
            pct = (self.completed / self.total) * 100
            bar_len = 30
            filled = int(bar_len * self.completed / self.total)
            bar = "█" * filled + "░" * (bar_len - filled)
            
            print(f"\r[{bar}] {self.completed}/{self.total} ({pct:.1f}%) | "
                  f"ETA: {eta_delta} | Finish: {finish_time.strftime('%H:%M:%S')}    ", end="", flush=True)


def main():
    # Create combinations with prompt index included
    indexed_prompts = list(enumerate(PROMPTS))
    combinations = [
        (engine, count, mode, idx, prompt)
        for engine, count, mode, (idx, prompt) in product(SIMULATION_ENGINES, COUNT_VALUES, CORRUPTION_MODES, indexed_prompts)
    ]
    total = len(combinations)
    tracker = ProgressTracker(total)
    
    print(f"🚀 Starting batch: {total} combinations ({len(SIMULATION_ENGINES)} engines × "
          f"{len(COUNT_VALUES)} counts × {len(CORRUPTION_MODES)} modes × {len(PROMPTS)} prompts)")
    print(f"   Started at: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    with ThreadPoolExecutor(max_workers=4) as executor:
        futures = [executor.submit(run_single, *args) for args in combinations]
        
        for future in as_completed(futures):
            try:
                future.result()  # Raise any exceptions
            except Exception as e:
                print(f"\n⚠ Task failed: {e}")
            tracker.task_completed()
    
    elapsed = time.time() - tracker.start_time
    elapsed_delta = timedelta(seconds=int(elapsed))
    print(f"\n\n✓ All {total} runs completed in {elapsed_delta}")


if __name__ == "__main__":
    main()
