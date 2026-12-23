# The figure scripts

These made the two raccoons on [In real life: two raccoons](https://idvorkin-ai-tools.github.io/3d-printing-field-map/real-life.html). Claude wrote them for these figures, so treat them as a worked example, not a product.

They run with [uv](https://docs.astral.sh/uv/), which fetches what they need. Make one folder for each figure, with the 3D shape (`.glb`) and a `figure.toml` in it. Start from the nearer file in `examples/`.

    export REPLICATE_API_TOKEN=...      # your own key; one shape costs about $0.30
    ./replicate_client.py run tencent/hunyuan-3d-3.6 picture.png larry/shape.glb --setting generate_type=Geometry
    ./inspect_figure.py look larry/shape.glb larry/look.png     # six views
    ./inspect_figure.py views larry                             # with a millimeter ruler
    ./inspect_figure.py cut larry x=-6 z=74                     # slice through it
    ./make_solid.py larry                                       # the repairs; about 3 GB of memory
    ./verify_print.py larry                                     # checks the files, estimates grams
    ./render_figure.py larry                                    # a picture of the result

What the settings mean:

- `source`, `name`: the shape file, and what to call the result.
- `ground`: two heights in millimeters. The outline at the second is carried down to the first, which joins the feet to the base.
- `keep`: boxes that are never thickened, such as the base and block numbers.
- `[rims]`, `[[tubes]]`: make round glasses and their thin arms solid.
- `[[gaps]]`: fill the pocket behind a beard, a moustache or a flap of clothing.
- `[strap]`: remove a strap the 3D model invented.

Figures are 100 mm tall with the front facing -Y. Every number is read off the `views` and `cut` pictures.
