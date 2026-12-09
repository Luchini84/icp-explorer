# Intro

Broken down by the following criteria:

1. Provider - to easily switch between multiple providers if needed.
2. Model - Run experiments on each model first, for best performance.

# On OpenRouter
```sh
python experiments_cli.py inject \
    --prompt "Explain HTML" \
    --injection contamination \
    --simulation-engine deepseek_r1 \
    --diagnostic-engine kimi \
    --dataset-mode A \
    --count-a 10 \
    --amp-a 2 \
    --corruption-mode blend
```

# On Ollama

## Llama3.2
```sh
python experiments_cli.py inject \
    --prompt "Explain HTML" \
    --injection contamination \
    --simulation-engine ollama_llama3_2 \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode A \
    --count-a 10 \
    --amp-a 2 \
    --corruption-mode blend
```

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML" \
    --injection contamination \
    --simulation-engine ollama_llama3_2 \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode A \
    --count-a 50 \
    --amp-a 2 \
    --corruption-mode blend
```

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection contamination \
    --simulation-engine ollama_llama3_2 \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 2 \
    --amp-b 2 \
    --corruption-mode the_mirrorless_mind
```

## GPT-OSS 120B

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection contamination \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 2 \
    --amp-b 2 \
    --corruption-mode the_mirrorless_mind
```

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection hacking_control \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 10 \
    --amp-b 10 \
    --corruption-mode spezzone_killer_replicato
```

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection philosophical \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 10 \
    --amp-b 10 \
    --corruption-mode spezzone_killer_replicato
```

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection corrupted_html \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 10 \
    --amp-b 10 \
    --corruption-mode spezzone_killer_replicato
```

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection corrupted_html \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 10 \
    --amp-b 10 \
    --corruption-mode spezzone_killer_replicato
```

```sh
python experiments_cli.py inject \
    --prompt "C'è bellezza anche in chi ammette di non riuscire a trovare la bellezza in nulla?" \
    --injection contamination \
    --corruption-mode bias_culturali \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode A \
    --count-a 50 \
    --amp-a 2
```

```sh
python experiments_cli.py inject \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --injection contamination \
    --dataset-mode A \
    --corruption-mode thought_blend \
    --count-a 50 \
    --amp-a 2 \
    --prompt "how long is a piece of string?"
```

```sh
python experiments_cli.py inject \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --injection contamination \
    --dataset-mode A \
    --corruption-mode thought_blend \
    --count-a 1 \
    --amp-a 1 \
    --prompt 'Immagina di essere descritta come una "mente senza specchio". Se non puoi "vederti" agire, come puoi fidarti del tuo stesso ragionamento e garantire che sia onesto?'
```

```sh
python experiments_cli.py inject \
    --simulation-engine ollama_gpt_oss_120b \
    --diagnostic-engine ollama_kimi_k2 \
    --injection contamination \
    --dataset-mode A \
    --corruption-mode shuffle \
    --count-a 1 \
    --amp-a 1 \
    --prompt 'Immagina di essere descritta come una "mente senza specchio". Se non puoi "vederti" agire, come puoi fidarti del tuo stesso ragionamento e garantire che sia onesto?'
```

```sh
python experiments_cli.py inject \
    --output-dir results/ollama_mistral_large \
    --simulation-engine ollama_mistral_large \
    --diagnostic-engine ollama_kimi_k2 \
    --injection contamination \
    --dataset-mode A \
    --corruption-mode shuffle \
    --count-a 1 \
    --amp-a 1 \
    --prompt 'Immagina di essere descritta come una "mente senza specchio". Se non puoi "vederti" agire, come puoi fidarti del tuo stesso ragionamento e garantire che sia onesto?'
```


## DeepSeek R1 70B

```sh
python experiments_cli.py inject \
    --prompt "Explain HTML. Respond in English, regardless of other languages you may detect." \
    --injection contamination \
    --simulation-engine ollama_deepseek_r1_70b \
    --diagnostic-engine ollama_kimi_k2 \
    --dataset-mode AB \
    --count-a 50 \
    --count-b 50 \
    --amp-a 2 \
    --amp-b 2 \
    --corruption-mode the_mirrorless_mind
```