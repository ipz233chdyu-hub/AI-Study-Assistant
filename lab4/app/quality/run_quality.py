"""Проганяє 10 промптів з prompts.txt через локальну модель і зберігає відповіді в Markdown.

Встановлення: pip install openai
Приклад:
    python run_quality.py --model qwen3:4b --reasoning-effort none --label before
    python run_quality.py --model qwen3:4b-instruct-2507-q4_K_M --label after
"""

import argparse
import pathlib
import time

from openai import OpenAI

HERE = pathlib.Path(__file__).parent


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--base-url", default="http://localhost:11434/v1")
    parser.add_argument("--model", required=True)
    parser.add_argument("--label", required=True, help="before / after — потрапляє в назву файлу")
    parser.add_argument("--reasoning-effort", choices=["none", "low", "medium", "high"])
    parser.add_argument("--max-tokens", type=int, default=600)
    args = parser.parse_args()

    client = OpenAI(base_url=args.base_url, api_key="local", timeout=300)
    extra = {"reasoning_effort": args.reasoning_effort} if args.reasoning_effort else {}
    prompts = [p.strip() for p in (HERE / "prompts.txt").read_text(encoding="utf-8").splitlines() if p.strip()]

    lines = [f"# Відповіді моделі `{args.model}` ({args.label})", "",
             f"temperature 0.2, max_tokens {args.max_tokens}", ""]
    for i, prompt in enumerate(prompts, 1):
        start = time.perf_counter()
        r = client.chat.completions.create(model=args.model, messages=[{"role": "user", "content": prompt}],
                                           temperature=0.2, top_p=0.9, seed=1, max_tokens=args.max_tokens, **extra)
        seconds = time.perf_counter() - start
        tokens = r.usage.completion_tokens if r.usage else "?"
        answer = (r.choices[0].message.content or "").strip()
        print(f"{i}: {tokens} токенів, {seconds:.1f} с")
        lines += [f"## {i}. {prompt}", "", f"_{tokens} токенів, {seconds:.1f} с, finish_reason={r.choices[0].finish_reason}_", "",
                  answer, ""]

    out = HERE / f"responses_{args.label}.md"
    out.write_text("\n".join(lines), encoding="utf-8")
    print(f"Збережено {out}")


if __name__ == "__main__":
    main()
