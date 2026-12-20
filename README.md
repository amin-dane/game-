🎲 بازی تاس دو نفره (Dice Game)

یک بازی تاس دو نفره در پایتون
هر بازیکن با زدن کلید `T` تاس می‌اندازد و امتیاز جمع می‌کند. بازیکنی که اول به 25 امتیاز برسد برنده است.

**قوانین بازی:**

- هر بازیکن در نوبت خود با زدن `T` تاس می‌اندازد
- برای وارد شدن به بازی بازیکن باید در اولین پرتاب عدد 6 بیاورد
- اگر بازیکن 6 بیاورد، یک پرتاب اضافه جایزه می‌گیرد
- اگر بازیکن 6 نیاورد و هنوز وارد بازی نشده و نوبتش به بازیکن بعدی می‌رسد
- اولین بازیکنی که مجموع امتیازش به 25 برسد برنده است

📋 **پیش‌نیازها:**

- **Python 3.6** یا بالاتر
- نیازی به نصب هیچ پکیج خارجی نیست (random داخل پایتون است)

**بررسی نسخه پایتون:**

``bash
python --version

**نصب و اجرا:**

**کلون کردن مخزن:**

git clone https://github.com/amin_dane/dice-game.git
cd dice-game

بعد از اجرای بازی این خروجی رو میبینی

player 1: enter your name: Amin

Hi Amin Wellcom

player 2: enter your name: Hossein

Hi Hossein Wellcom

press S to start the game or press E to exit the game:

کلید S رو بزن تا بازی شروع بشه

در هر نوبت کلید T رو بزن تا تاس بندازی

در هرجای بازی کلید E رو بزنی از بازی خارج میشی


**نمونه اجرای بازی:**

player 1: enter your name: Amin

Hi Amin Wellcom

player 2: enter your name: Hossein

Hi Hossein Wellcom

press S to start the game or press E to exit the game: S

Amin: press T to throw the dice: T

Dice is 6. Ali has entered the game. You get a prize!

Amin: press T to throw dice: T

Amin moves 4 spaces.

Amin is in 4th position

Hossein: press T to throw the dice: T

Dice is 3. Failed!

Amin: press T to throw dice: T

...

Amin wins!

game over

