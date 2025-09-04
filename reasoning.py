import argparse
import json
import os
from datetime import datetime
from typing import Dict, Any, List

from api_client import create_client_from_env
from prompt import SOLVE, JUDGE, IMPROVE


def read_text_file(path: str) -> str:
    if not os.path.exists(path):
        raise FileNotFoundError(f'file not found: {path}')
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()


def ensure_dir(path: str) -> None:
    os.makedirs(path, exist_ok=True)


def md_escape(text: str) -> str:
    return text.replace('\r\n', '\n')


def save_json(path: str, data: Any) -> None:
    with open(path, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=2)


def append_markdown(path: str, content: str) -> None:
    with open(path, 'a', encoding='utf-8') as f:
        f.write(content)


def run_iteration(client, problem_text: str, extra_text: str, memory: Dict[str, Any], round_index: int, max_tokens: int, temperature: float) -> Dict[str, Any]:
    messages_solve = [
        {"role": "system", "content": SOLVE.strip()},
        {"role": "user", "content": f"Problem statement:\n{problem_text}\n\nAdditional requirements:\n{extra_text}"},
    ]
    solve_out, solve_raw = client.chat_completion(messages_solve, max_tokens=max_tokens, temperature=temperature)

    messages_judge = [
        {"role": "system", "content": JUDGE.strip()},
        {"role": "user", "content": solve_out},
    ]
    judge_out, judge_raw = client.chat_completion(messages_judge, max_tokens=max_tokens, temperature=0.2)

    messages_improve = [
        {"role": "system", "content": IMPROVE.strip()},
        {"role": "user", "content": json.dumps({
            "problem": problem_text,
            "extra": extra_text,
            "previous_solve": solve_out,
            "judge_log": judge_out,
        }, ensure_ascii=False)}
    ]
    improve_out, improve_raw = client.chat_completion(messages_improve, max_tokens=max_tokens, temperature=temperature)

    return {
        "round": round_index,
        "solve": solve_out,
        "judge": judge_out,
        "improve": improve_out,
        "raw": {
            "solve": solve_raw,
            "judge": judge_raw,
            "improve": improve_raw,
        }
    }


def main():
    parser = argparse.ArgumentParser(description='Math Modeling Assistant Iterative Runner')
    parser.add_argument('--problem_txt', type=str, default='problem.txt', help='problem text file')
    parser.add_argument('--extra_txt', type=str, default='extra.txt', help='additional requirements file')
    parser.add_argument('--env', type=str, default='api.ENV')
    parser.add_argument('--rounds', type=int, default=3)
    parser.add_argument('--outdir', type=str, default='outputs')
    parser.add_argument('--run_name', type=str, default='run')
    parser.add_argument('--max_tokens', type=int, default=15000)
    parser.add_argument('--temperature', type=float, default=0.2)
    args = parser.parse_args()

    client = create_client_from_env(args.env)

    problem_text = read_text_file(args.problem_txt)
    extra_text = read_text_file(args.extra_txt)

    timestamp = datetime.now().strftime('%Y%m%d-%H%M%S')
    run_dir = os.path.join(args.outdir, f'{args.run_name}-{timestamp}')
    ensure_dir(run_dir)

    trace_md = os.path.join(run_dir, 'trace.md')
    final_md = os.path.join(run_dir, 'final.md')
    memory_json = os.path.join(run_dir, 'memory.json')

    memory: Dict[str, Any] = {
        "meta": {
            "rounds": args.rounds,
            "max_tokens": args.max_tokens,
            "temperature": args.temperature,
        },
        "context": {
            "problem": problem_text,
            "extra": extra_text,
        },
        "iterations": []  # each item: solve/judge/improve
    }

    append_markdown(trace_md, f"# Iteration Trace\n\nTotal rounds: {args.rounds}\n\n")

    last_solution: str = ''
    for i in range(1, args.rounds + 1):
        result = run_iteration(client, problem_text, extra_text, memory, i, args.max_tokens, args.temperature)
        memory['iterations'].append(result)

    append_markdown(trace_md, f"## Round {i}\n\n")
    append_markdown(trace_md, f"### SOLVE Output\n\n{md_escape(result['solve'])}\n\n")
    append_markdown(trace_md, f"### JUDGE Output\n\n{md_escape(result['judge'])}\n\n")
    append_markdown(trace_md, f"### IMPROVE Output\n\n{md_escape(result['improve'])}\n\n")

        save_json(memory_json, memory)
        last_solution = result['improve'] if result['improve'] else result['solve']

    # Final consolidation: ask model once more to produce final version from last improve
    final_messages = [
        {"role": "system", "content": SOLVE.strip()},
        {"role": "user", "content": f"Please generate the final complete version based on the following improved draft:\n\n{last_solution}"},
    ]
    final_text, _ = client.chat_completion(final_messages, max_tokens=args.max_tokens, temperature=args.temperature)
    with open(final_md, 'w', encoding='utf-8') as f:
        f.write(md_escape(final_text))

    # Save final back to memory
    memory['final'] = final_text
    save_json(memory_json, memory)

    print(f'[OK] Trace: {trace_md}')
    print(f'[OK] Final: {final_md}')
    print(f'[OK] Memory: {memory_json}')


if __name__ == '__main__':
    main()


