import utils


def post_setup():
    distribution = utils.get_distribution().lower()
    if distribution == "fedora":
        from .fedora import fedora_post_setup
        fedora_post_setup()
    else:
        raise RuntimeError(f"Unsupported Linux distribution: {distribution}")
    