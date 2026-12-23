#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["typer"]
# ///
"""Small Replicate client: find a model, see its inputs, turn a picture into a 3D shape."""

import base64
import json
import mimetypes
import os
import time
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Annotated, Any

import typer

API = "https://api.replicate.com/v1/"
app = typer.Typer(help=__doc__, add_completion=False)


def call(path: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
    token = os.environ["REPLICATE_API_TOKEN"]  # your own, from replicate.com
    request = urllib.request.Request(
        path if path.startswith("https://") else API + path,
        json.dumps(body).encode() if body is not None else None,
        {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "print-tool/1",
        },
    )
    with urllib.request.urlopen(request, timeout=60) as reply:
        return json.load(reply)


@app.command()
def search(words: str) -> None:
    """List models that match."""
    for hit in call("search?query=" + urllib.parse.quote(words)).get("models", []):
        m = hit.get("model", hit)
        about = (m.get("description") or "")[:110]
        print(f"{m.get('owner')}/{m.get('name')}  runs {m.get('run_count')}  {about}")


@app.command()
def schema(model: str) -> None:
    """Show a model's inputs."""
    version = call("models/" + model)["latest_version"]
    inputs = version["openapi_schema"]["components"]["schemas"]["Input"]["properties"]
    print(json.dumps(inputs, indent=1))


@app.command()
def run(
    model: str,
    picture: Path,
    out: Path,
    setting: Annotated[
        list[str] | None, typer.Option(help="name=value, repeatable")
    ] = None,
    picture_input: Annotated[
        str, typer.Option(help="the model's name for the picture")
    ] = "image",
) -> None:
    """Run MODEL on PICTURE and save the file it makes as OUT. This costs money."""
    kind = mimetypes.guess_type(picture.name)[0] or "image/png"
    data = base64.b64encode(picture.read_bytes()).decode()
    inputs: dict[str, Any] = {picture_input: f"data:{kind};base64,{data}"}
    for pair in setting or []:
        name, _, value = pair.partition("=")
        try:
            inputs[name] = json.loads(value)
        except json.JSONDecodeError:
            inputs[name] = value
    version = call("models/" + model)["latest_version"]["id"]
    job = call("predictions", {"version": version, "input": inputs})
    print("started", job["id"], flush=True)
    while job["status"] in ("starting", "processing"):
        time.sleep(4)
        job = call(job["urls"]["get"])
    if job["status"] != "succeeded":
        raise SystemExit(f"{job['status']}: {job.get('error')}")
    result = job["output"]
    url = result[0] if isinstance(result, list) else result
    if not isinstance(url, str):
        raise SystemExit(f"no single file in the output: {json.dumps(result)[:600]}")
    request = urllib.request.Request(url, headers={"User-Agent": "print-tool/1"})
    with urllib.request.urlopen(request, timeout=300) as reply:
        out.write_bytes(reply.read())
    print("saved", out, f"{out.stat().st_size / 1e6:.1f} MB", job.get("metrics"))


if __name__ == "__main__":
    app()
