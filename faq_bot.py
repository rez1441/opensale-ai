
# OpenSale AI - Version 0.1
# Simple Persian Customer Support Bot

def normalize(text):
    text = text.strip().lower()
    text = text.replace("ي", "ی").replace("ك", "ک")
    return " ".join(text.split())


FAQ = {
    "قیمت": "برای اطلاع از قیمت محصولات، لطفاً نام محصول را بفرستید.",
    "ارسال": "سفارش‌ها طبق شرایط فروشگاه ارسال می‌شوند.",
    "ساعت کاری": "لطفاً برای اطلاع از ساعت کاری با فروشگاه تماس بگیرید.",
    "موجودی": "برای بررسی موجودی، نام محصول را ارسال کنید.",
    "پرداخت": "لطفاً روش پرداخت موردنظر خود را اعلام کنید."
}


def get_answer(question):
    question = normalize(question)

    for keyword, answer in FAQ.items():
        if normalize(keyword) in question:
            return answer

    return "پاسخ این سؤال هنوز ثبت نشده است. لطفاً با پشتیبانی تماس بگیرید."


def main():
    print("به دستیار OpenSale AI خوش آمدید!")
    print("برای خروج، کلمه خروج را وارد کنید.")

    while True:
        question = input("\nسؤال شما: ")

        if normalize(question) == "خروج":
            print("خدانگهدار!")
            break

        print("پاسخ:", get_answer(question))


if __name__ == "__main__":
    main()
