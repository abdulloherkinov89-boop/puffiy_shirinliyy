from sqlalchemy import delete, text

from backend.database import (
    _get_engine,
    add_category,
    add_product,
    cart_items,
    categories,
    initialize_database,
    products,
)

CATEGORY_NAMES = [
    "Mini art setlar",
    "Mevali musslar",
    "Ekzotik musslar",
    "Yong'oq va shokoladli",
]

CATALOG = [
    (
        "XXL mini art",
        350000,
        "Mini art setlar",
        "14 dona turli xil rangli va mazali mini muss art mevalar to'plami.",
        "/frontend/uploads/wirinly/xxl-mini-art.jpg",
    ),
    (
        "Mini Art Box",
        135000,
        "Mini art setlar",
        "Shaffof sovg'a qutisidagi saralangan mini muss art mevalar to'plami.",
        "/frontend/uploads/wirinly/mini-art-box.jpg",
    ),
    (
        "Cherry",
        90000,
        "Mevali musslar",
        "Olcha shaklidagi qizil shokolad qobiqli, ichida mayin krem va olcha nachinkali muss desert.",
        "/frontend/uploads/wirinly/cherry.jpg",
    ),
    (
        "Melon",
        90000,
        "Mevali musslar",
        "Qovun shaklidagi nozik qobiqli, ichida xushbo'y qovun nachinkali muss desert.",
        "/frontend/uploads/wirinly/melon.jpg",
    ),
    (
        "Peach",
        90000,
        "Mevali musslar",
        "Shaftoli shaklidagi baxmal qoplamali, nozik shaftoli ta'mli muss desert.",
        "/frontend/uploads/wirinly/peach.jpg",
    ),
    (
        "Orange",
        90000,
        "Mevali musslar",
        "Apelsin shaklidagi sitrus qoplamali, yangicha ta'mli muss desert.",
        "/frontend/uploads/wirinly/orange.jpg",
    ),
    (
        "Dovcha",
        90000,
        "Mevali musslar",
        "Yashil dovcha shaklidagi, yorqin va mayin ta'mli muss art desert.",
        "/frontend/uploads/wirinly/dovcha.jpg",
    ),
    (
        "Dragon",
        90000,
        "Ekzotik musslar",
        "Dragon fruit shaklidagi, ichida tabiiy pitaxaya bo'laklari va mayin mussli desert.",
        "/frontend/uploads/wirinly/dragon.jpg",
    ),
    (
        "Арахис",
        90000,
        "Yong'oq va shokoladli",
        "Yeryong'oq shaklidagi yaltiroq karamel-shokolad qoplamali muss desert.",
        "/frontend/uploads/wirinly/arahis.jpg",
    ),
    (
        "Almond (Миндаль)",
        90000,
        "Yong'oq va shokoladli",
        "Bodom shaklidagi qovurilgan shokolad qoplamali muss desert.",
        "/frontend/uploads/wirinly/almond.jpg",
    ),
    (
        "Арт Финик (Рамадан)",
        90000,
        "Yong'oq va shokoladli",
        "Qora shokolad bilan qoplangan, mayin krem va bodomli art xurmo deserti.",
        "/frontend/uploads/wirinly/art-finik.jpg",
    ),
]


def reset_catalog(*, clear_only: bool = False) -> None:
    initialize_database()
    engine = _get_engine()

    with engine.begin() as connection:
        connection.execute(delete(cart_items))
        connection.execute(delete(products))
        connection.execute(delete(categories))
        if engine.dialect.name == "sqlite":
            connection.execute(
                text(
                    "DELETE FROM sqlite_sequence WHERE name IN ('categories', 'products')"
                )
            )

    if clear_only:
        print("Baza tozalandi (cart_items, products, categories).")
        return

    category_ids: dict[str, int] = {}
    for name in CATEGORY_NAMES:
        category_ids[name] = add_category(name)

    for name, price, category_name, about, image_url in CATALOG:
        add_product(
            name=name,
            price=price,
            image_url=image_url,
            category_id=category_ids[category_name],
            about=about,
        )

    print(
        f"Baza tozalandi va yangilandi: {len(CATEGORY_NAMES)} ta kategoriya, {len(CATALOG)} ta Wirinly mahsuloti qo'shildi."
    )


def main() -> None:
    reset_catalog()


if __name__ == "__main__":
    main()
