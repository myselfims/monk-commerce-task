# Coupon Management API (Django + DRF)

This project is a RESTful API for managing and applying different types of discount coupons on an e-commerce platform. It supports cart-wise, product-wise, and BxGy (Buy X Get Y) coupons. More coupon types can be added in the future.

---

## Implemented Cases

1. **Cart-wise Coupons**
   - Applies discount to entire cart if total exceeds a threshold.
   - Example: 10% off if cart total > 100.

2. **Product-wise Coupons**
   - Applies discount to specific product(s) in the cart.
   - Example: 20% off on product with id=1.

3. **BxGy Coupons**
   - Buy X products, Get Y products free.
   - Supports repetition limit.
   - Example: Buy 6 of [product 1 or 2] and get 2 of [product 3] free.

4. **API Endpoints**
   - `POST /coupons`: Create a new coupon
   - `GET /coupons`: Get all coupons
   - `GET /coupons/{id}`: Get specific coupon
   - `PUT /coupons/{id}`: Update coupon
   - `DELETE /coupons/{id}`: Delete coupon
   - `POST /applicable-coupons`: Get all applicable coupons for a cart
   - `POST /apply-coupon/{id}`: Apply a specific coupon to a cart

---

## Unimplemented Cases

- User-specific coupons (not implemented due to time limit)
- Coupon usage tracking (e.g. how many times a user used a coupon)
- Product categories or tags in BxGy (only product IDs supported for now)
- Coupon stacking (applying multiple coupons together)
- Applying coupons based on user role or location

---

## Limitations

- All coupon logic is stored inside the view functions, not yet refactored to services/helpers.
- Products are handled as plain dicts in the cart, not from a real database model.
- No admin panel customization.
- No authentication or user management added.
- No test cases written for edge cases or invalid coupon payloads.

---

## Assumptions

- `product_id` is passed directly in cart items; product details are not fetched from DB.
- The `details` field is a JSONField and is structured correctly when creating a coupon.
- Coupons are valid only if `is_active = true` and current date is between `valid_from` and `valid_to`.
- Repetition in BxGy means how many times the free products can be applied.
- Cart items contain correct price, quantity, and product_id — no validation of data source.
- Coupon IDs used in `/apply-coupon/{id}` are valid and exist.

---

## To Run

1. Clone repo  
2. Create virtualenv  
3. Install dependencies  
4. Run migrations  
5. Start dev server  
6. Use Postman or DRF UI to test endpoints


