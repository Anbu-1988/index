import streamlit as st

# ---------------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------------

st.set_page_config(
    page_title="ÉLÉGANCE | Fashion Boutique",
    page_icon="👗",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# ---------------------------------------------------------
# PRODUCTS
# ---------------------------------------------------------

PRODUCTS = [
    {
        "id": 1,
        "name": "Midnight Satin Dress",
        "category": "Evening",
        "price": 2499,
        "old_price": 2999,
        "color": "Black",
        "sizes": ["XS", "S", "M", "L", "XL"],
        "emoji": "🖤",
        "description": "Elegant satin evening dress with a timeless silhouette.",
        "rating": 4.9,
    },
    {
        "id": 2,
        "name": "Rose Garden Dress",
        "category": "Floral",
        "price": 1899,
        "old_price": 2299,
        "color": "Pink",
        "sizes": ["S", "M", "L", "XL"],
        "emoji": "🌸",
        "description": "Soft floral dress designed for a romantic everyday look.",
        "rating": 4.8,
    },
    {
        "id": 3,
        "name": "Ivory Pearl Dress",
        "category": "Party",
        "price": 3299,
        "old_price": 3799,
        "color": "Ivory",
        "sizes": ["XS", "S", "M", "L"],
        "emoji": "🤍",
        "description": "Premium ivory dress with a sophisticated pearl-inspired finish.",
        "rating": 5.0,
    },
    {
        "id": 4,
        "name": "Lavender Dream Dress",
        "category": "Casual",
        "price": 1599,
        "old_price": 1999,
        "color": "Lavender",
        "sizes": ["S", "M", "L", "XL"],
        "emoji": "💜",
        "description": "Lightweight lavender dress perfect for brunch and weekends.",
        "rating": 4.7,
    },
    {
        "id": 5,
        "name": "Emerald Luxe Dress",
        "category": "Evening",
        "price": 2799,
        "old_price": 3299,
        "color": "Green",
        "sizes": ["XS", "S", "M", "L", "XL"],
        "emoji": "💚",
        "description": "Statement emerald dress made for unforgettable evenings.",
        "rating": 4.9,
    },
    {
        "id": 6,
        "name": "Champagne Glow Dress",
        "category": "Party",
        "price": 2999,
        "old_price": 3499,
        "color": "Champagne",
        "sizes": ["S", "M", "L"],
        "emoji": "✨",
        "description": "Chic champagne party dress with an elegant modern cut.",
        "rating": 4.8,
    },
    {
        "id": 7,
        "name": "Ocean Blue Dress",
        "category": "Casual",
        "price": 1799,
        "old_price": 2199,
        "color": "Blue",
        "sizes": ["XS", "S", "M", "L"],
        "emoji": "💙",
        "description": "Fresh blue silhouette with a comfortable relaxed fit.",
        "rating": 4.6,
    },
    {
        "id": 8,
        "name": "Ruby Romance Dress",
        "category": "Party",
        "price": 2699,
        "old_price": 3199,
        "color": "Red",
        "sizes": ["S", "M", "L", "XL"],
        "emoji": "❤️",
        "description": "Bold ruby-red dress for parties and special occasions.",
        "rating": 4.9,
    },
]

# ---------------------------------------------------------
# SESSION STATE
# ---------------------------------------------------------

if "cart" not in st.session_state:
    st.session_state.cart = []

if "wishlist" not in st.session_state:
    st.session_state.wishlist = []

if "page" not in st.session_state:
    st.session_state.page = "Shop"


# ---------------------------------------------------------
# CUSTOM CSS
# ---------------------------------------------------------

st.markdown(
    """
    <style>

    /* Main background */
    .stApp {
        background: #fffaf8;
        color: #29201e;
    }

    /* Remove default top padding */
    .block-container {
        padding-top: 1rem;
        max-width: 1400px;
    }

    /* Header */
    .brand {
        font-family: Georgia, serif;
        font-size: 34px;
        font-weight: 700;
        letter-spacing: 5px;
        color: #3b2926;
    }

    .tagline {
        color: #a17b72;
        font-size: 12px;
        letter-spacing: 3px;
        margin-top: -8px;
    }

    /* Hero */
    .hero {
        background:
            linear-gradient(
                110deg,
                #f1d9d2 0%,
                #f8e9e4 45%,
                #ead2cc 100%
            );
        border-radius: 28px;
        padding: 55px 60px;
        margin: 20px 0 35px 0;
        min-height: 330px;
        display: flex;
        align-items: center;
    }

    .hero-small {
        color: #8d665e;
        letter-spacing: 4px;
        font-size: 12px;
        font-weight: 700;
    }

    .hero-title {
        font-family: Georgia, serif;
        font-size: 55px;
        line-height: 1.05;
        color: #342320;
        margin: 12px 0;
    }

    .hero-text {
        color: #705852;
        font-size: 16px;
        max-width: 550px;
        line-height: 1.7;
    }

    .hero-price {
        font-family: Georgia, serif;
        font-size: 23px;
        color: #7e5148;
        margin-top: 18px;
    }

    /* Product card */
    .product-image {
        height: 280px;
        border-radius: 20px;
        background: linear-gradient(
            145deg,
            #f7e9e5,
            #ead5cf
        );
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 105px;
    }

    .product-name {
        font-family: Georgia, serif;
        font-size: 21px;
        font-weight: 700;
        margin-top: 15px;
        color: #352421;
    }

    .product-category {
        color: #a57d74;
        font-size: 11px;
        letter-spacing: 2px;
        text-transform: uppercase;
    }

    .product-description {
        color: #806d68;
        font-size: 13px;
        line-height: 1.5;
        min-height: 40px;
    }

    .price {
        font-size: 20px;
        font-weight: 700;
        color: #5d3730;
    }

    .old-price {
        text-decoration: line-through;
        color: #b7a29d;
        margin-left: 8px;
        font-size: 13px;
    }

    /* Buttons */
    .stButton > button {
        border-radius: 12px;
        border: 1px solid #d7b8af;
        background: #fff;
        color: #5c3b35;
        font-weight: 600;
        transition: 0.2s;
    }

    .stButton > button:hover {
        border-color: #9f6b61;
        color: #8b554a;
    }

    /* Section */
    .section-title {
        font-family: Georgia, serif;
        font-size: 34px;
        color: #3c2925;
        margin-bottom: 5px;
    }

    .section-subtitle {
        color: #917c77;
        margin-bottom: 25px;
    }

    /* Cart */
    .cart-box {
        background: white;
        border: 1px solid #eadbd7;
        border-radius: 18px;
        padding: 20px;
        margin-bottom: 12px;
    }

    .cart-title {
        font-family: Georgia, serif;
        font-size: 20px;
        font-weight: 700;
    }

    /* Footer */
    .footer {
        text-align: center;
        padding: 50px 20px 20px;
        color: #9a8580;
        font-size: 13px;
    }

    /* Divider */
    hr {
        border-color: #eadbd7 !important;
    }

    /* Mobile */
    @media (max-width: 700px) {
        .hero {
            padding: 35px 25px;
        }

        .hero-title {
            font-size: 39px;
        }

        .brand {
            font-size: 25px;
        }

        .product-image {
            height: 220px;
        }
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ---------------------------------------------------------
# HELPER FUNCTIONS
# ---------------------------------------------------------

def format_price(price):
    return f"₹{price:,}"


def get_product(product_id):
    return next(
        (p for p in PRODUCTS if p["id"] == product_id),
        None
    )


def add_to_cart(product_id, size):
    product = get_product(product_id)

    if not product:
        return

    for item in st.session_state.cart:
        if item["id"] == product_id and item["size"] == size:
            item["quantity"] += 1
            return

    st.session_state.cart.append({
        "id": product_id,
        "name": product["name"],
        "price": product["price"],
        "size": size,
        "quantity": 1
    })


def remove_from_cart(index):
    if 0 <= index < len(st.session_state.cart):
        st.session_state.cart.pop(index)


def cart_total():
    return sum(
        item["price"] * item["quantity"]
        for item in st.session_state.cart
    )


def cart_count():
    return sum(
        item["quantity"]
        for item in st.session_state.cart
    )


# ---------------------------------------------------------
# HEADER
# ---------------------------------------------------------

header_left, header_right = st.columns([4, 2])

with header_left:
    st.markdown(
        '<div class="brand">ÉLÉGANCE</div>'
        '<div class="tagline">MODERN WOMEN’S FASHION</div>',
        unsafe_allow_html=True
    )

with header_right:

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("SHOP", use_container_width=True):
            st.session_state.page = "Shop"

    with c2:
        if st.button(
            f"♡ {len(st.session_state.wishlist)}",
            use_container_width=True
        ):
            st.session_state.page = "Wishlist"

    with c3:
        if st.button(
            f"🛍 {cart_count()}",
            use_container_width=True
        ):
            st.session_state.page = "Cart"


st.divider()


# ---------------------------------------------------------
# HERO
# ---------------------------------------------------------

if st.session_state.page == "Shop":

    st.markdown(
        """
        <div class="hero">

            <div>
                <div class="hero-small">
                    NEW SEASON · 2026 COLLECTION
                </div>

                <div class="hero-title">
                    Elegance<br>
                    in every step.
                </div>

                <div class="hero-text">
                    Discover timeless dresses designed for
                    confident women. Beautiful silhouettes,
                    premium details and effortless style.
                </div>

                <div class="hero-price">
                    New arrivals from ₹1,599
                </div>
            </div>

        </div>
        """,
        unsafe_allow_html=True
    )


# ---------------------------------------------------------
# SHOP PAGE
# ---------------------------------------------------------

if st.session_state.page == "Shop":

    st.markdown(
        '<div class="section-title">The Collection</div>'
        '<div class="section-subtitle">'
        'Curated pieces for every beautiful moment.'
        '</div>',
        unsafe_allow_html=True
    )

    filter1, filter2, filter3 = st.columns([2, 2, 3])

    with filter1:
        search = st.text_input(
            "Search",
            placeholder="Search dresses..."
        )

    with filter2:
        category = st.selectbox(
            "Category",
            ["All", "Evening", "Floral", "Party", "Casual"]
        )

    with filter3:
        sort = st.selectbox(
            "Sort by",
            [
                "Featured",
                "Price: Low to High",
                "Price: High to Low",
                "Rating"
            ]
        )

    filtered = PRODUCTS.copy()

    if search:
        filtered = [
            p for p in filtered
            if search.lower() in p["name"].lower()
            or search.lower() in p["description"].lower()
        ]

    if category != "All":
        filtered = [
            p for p in filtered
            if p["category"] == category
        ]

    if sort == "Price: Low to High":
        filtered.sort(key=lambda x: x["price"])

    elif sort == "Price: High to Low":
        filtered.sort(
            key=lambda x: x["price"],
            reverse=True
        )

    elif sort == "Rating":
        filtered.sort(
            key=lambda x: x["rating"],
            reverse=True
        )

    st.write("")

    # Product grid
    for row in range(0, len(filtered), 4):

        cols = st.columns(4)

        for col, product in zip(
            cols,
            filtered[row:row + 4]
        ):

            with col:

                st.markdown(
                    f"""
                    <div class="product-image">
                        {product["emoji"]}
                    </div>

                    <div class="product-category">
                        {product["category"]}
                    </div>

                    <div class="product-name">
                        {product["name"]}
                    </div>

                    <div class="product-description">
                        {product["description"]}
                    </div>

                    <div style="margin:10px 0;">
                        ⭐ {product["rating"]}
                    </div>

                    <div>
                        <span class="price">
                            {format_price(product["price"])}
                        </span>

                        <span class="old-price">
                            {format_price(product["old_price"])}
                        </span>
                    </div>
                    """,
                    unsafe_allow_html=True
                )

                size = st.selectbox(
                    "Size",
                    product["sizes"],
                    key=f"size_{product['id']}"
                )

                b1, b2 = st.columns(2)

                with b1:
                    if st.button(
                        "Add to Bag",
                        key=f"add_{product['id']}",
                        use_container_width=True
                    ):
                        add_to_cart(
                            product["id"],
                            size
                        )

                        st.success("Added!")

                with b2:

                    is_wishlisted = (
                        product["id"]
                        in st.session_state.wishlist
                    )

                    if st.button(
                        "♥" if is_wishlisted else "♡",
                        key=f"wish_{product['id']}",
                        use_container_width=True
                    ):

                        if is_wishlisted:
                            st.session_state.wishlist.remove(
                                product["id"]
                            )
                        else:
                            st.session_state.wishlist.append(
                                product["id"]
                            )

                        st.rerun()

                st.write("")


# ---------------------------------------------------------
# WISHLIST
# ---------------------------------------------------------

elif st.session_state.page == "Wishlist":

    st.markdown(
        '<div class="section-title">Your Wishlist ♡</div>'
        '<div class="section-subtitle">'
        'Your favorite pieces, saved for later.'
        '</div>',
        unsafe_allow_html=True
    )

    wishlist_products = [
        p for p in PRODUCTS
        if p["id"] in st.session_state.wishlist
    ]

    if not wishlist_products:

        st.info(
            "Your wishlist is empty. "
            "Tap ♡ on products you love."
        )

    else:

        for product in wishlist_products:

            col1, col2, col3 = st.columns([1, 4, 1])

            with col1:
                st.markdown(
                    f"""
                    <div style="
                        font-size:60px;
                        background:#f5e6e2;
                        border-radius:15px;
                        text-align:center;
                        padding:20px;
                    ">
                        {product["emoji"]}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col2:
                st.markdown(
                    f"""
                    <div class="product-name">
                        {product["name"]}
                    </div>

                    <div class="product-category">
                        {product["category"]}
                    </div>

                    <p>{product["description"]}</p>

                    <div class="price">
                        {format_price(product["price"])}
                    </div>
                    """,
                    unsafe_allow_html=True
                )

            with col3:

                if st.button(
                    "Remove",
                    key=f"remove_wish_{product['id']}"
                ):
                    st.session_state.wishlist.remove(
                        product["id"]
                    )
                    st.rerun()

            st.divider()


# ---------------------------------------------------------
# CART
# ---------------------------------------------------------

elif st.session_state.page == "Cart":

    st.markdown(
        '<div class="section-title">Shopping Bag 🛍</div>'
        '<div class="section-subtitle">'
        'Review your selected pieces.'
        '</div>',
        unsafe_allow_html=True
    )

    if not st.session_state.cart:

        st.info(
            "Your shopping bag is empty."
        )

        if st.button("Continue Shopping"):
            st.session_state.page = "Shop"
            st.rerun()

    else:

        left, right = st.columns([2, 1])

        with left:

            for index, item in enumerate(
                st.session_state.cart
            ):

                st.markdown(
                    f"""
                    <div class="cart-box">

                        <div class="cart-title">
                            {item["name"]}
                        </div>

                        <p style="color:#8b7772;">
                            Size: {item["size"]}
                        </p>

                        <strong>
                            {format_price(item["price"])}
                        </strong>

                    </div>
                    """,
                    unsafe_allow_html=True
                )

                c1, c2, c3 = st.columns(3)

                with c1:

                    if st.button(
                        "−",
                        key=f"minus_{index}"
                    ):

                        item["quantity"] -= 1

                        if item["quantity"] <= 0:
                            remove_from_cart(index)

                        st.rerun()

                with c2:

                    st.markdown(
                        f"""
                        <div style="
                            text-align:center;
                            padding:8px;
                            font-weight:bold;
                        ">
                            {item["quantity"]}
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                with c3:

                    if st.button(
                        "+",
                        key=f"plus_{index}"
                    ):

                        item["quantity"] += 1
                        st.rerun()

                if st.button(
                    "Remove item",
                    key=f"remove_cart_{index}"
                ):

                    remove_from_cart(index)
                    st.rerun()

                st.write("")

        with right:

            subtotal = cart_total()
            shipping = 0 if subtotal >= 3000 else 99
            total = subtotal + shipping

            st.markdown(
                """
                <div class="cart-box">
                    <h2 style="font-family:Georgia,serif;">
                        Order Summary
                    </h2>
                </div>
                """,
                unsafe_allow_html=True
            )

            st.write(
                f"Subtotal: **{format_price(subtotal)}**"
            )

            st.write(
                f"Shipping: **{format_price(shipping)}**"
            )

            if subtotal >= 3000:
                st.success("Free shipping applied!")

            st.divider()

            st.markdown(
                f"""
                <h2 style="font-family:Georgia,serif;">
                    Total: {format_price(total)}
                </h2>
                """,
                unsafe_allow_html=True
            )

            if st.button(
                "Proceed to Checkout",
                use_container_width=True
            ):

                st.success(
                    "Thank you! Your order has been "
                    "prepared for checkout."
                )

                st.balloons()


# ---------------------------------------------------------
# FOOTER
# ---------------------------------------------------------

st.markdown(
    """
    <div class="footer">
        <hr>

        <div style="
            font-family:Georgia,serif;
            font-size:24px;
            letter-spacing:4px;
            color:#59403a;
            margin-bottom:10px;
        ">
            ÉLÉGANCE
        </div>

        Modern fashion · Timeless elegance

        <br><br>

        © 2026 ÉLÉGANCE Fashion Boutique
    </div>
    """,
    unsafe_allow_html=True
)
