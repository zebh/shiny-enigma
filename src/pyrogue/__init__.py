import tcod.context
import tcod.tileset


def main() -> None:
    tileset = tcod.tileset.load_tileset(
        "data/Alloy_curses_12x12.png",
        columns=16,
        rows=16,
        charmap=tcod.tileset.CHARMAP_CP437,
    )
    tcod.tileset.procedural_block_elemnts(tileset=tileset)
    with tcod.context.new(tileset=tileset) as context:
        pass


if __name__ == "__main__":
    main()
