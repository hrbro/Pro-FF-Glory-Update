# Riddo Glory — Railway Deploy

## নতুন ড্যাশবোর্ডে যা আছে
- নতুন Gaming Blue / Dark UI
- Member login ও registration
- Credit wallet ও coupon redeem
- Admin থেকে coupon তৈরি (credit + expiry)
- Admin থেকে user credit add/deduct
- Member credit transaction history
- Railway start command ও health check

## Railway-তে চালানো
1. এই ZIP extract করে পুরো `RCX_GG_BOT` folder একটি GitHub repository-তে upload/push করুন।
2. Railway → New Project → Deploy from GitHub Repo থেকে repository নির্বাচন করুন।
3. Railway service-এর Variables-এ যোগ করুন:
   - `ADMIN_PASSWORD` = শক্তিশালী, ইউনিক admin password
   - `DATA_DIR` = `/data`
4. Railway service → Settings → Volumes থেকে একটি Volume তৈরি করে Mount Path দিন `/data`। এটি জরুরি: users, credits, coupons, teams ও JSON data স্থায়ী রাখবে।
5. Deploy করুন। Railway `railway.json` থেকে `python railway_start.py` চালাবে।
6. Deploy শেষ হলে service domain খুলুন। Member login page `/` এবং admin panel `/admin-panel`।

## Admin ব্যবহার
- Admin panel: `/admin-panel`
- Password: Railway Variables-এ দেওয়া `ADMIN_PASSWORD`
- Coupon তৈরি: code ঐচ্ছিক; খালি রাখলে স্বয়ংক্রিয় কোড তৈরি হবে। Credits ও expiry days দিন। Expiry `0` হলে মেয়াদ থাকবে না। প্রতিটি coupon একবারই redeem করা যাবে।
- User credit adjustment: ধনাত্মক সংখ্যা দিলে credit যোগ হবে, ঋণাত্মক দিলে কমবে। Balance শূন্যের নিচে যাবে না।

## গুরুত্বপূর্ণ
- এখানে coupon-based credit recharge আছে; bKash/Nagad/card payment gateway যোগ করা হয়নি। Admin coupon তৈরি করে গ্রাহককে কোড দিলে গ্রাহক redeem করতে পারবেন।
- Railway Volume `/data` mount না করলে redeploy/restart-এ JSON data হারাতে পারে।
- `ADMIN_PASSWORD` অবশ্যই Railway Variables-এ সেট করুন। আগের default `RCX` আর ব্যবহার করা হয় না।
- পুরোনো সোর্সের game/API automation modules অক্ষত রাখা হয়েছে; UI, coupon/credit handling ও Railway entry/deploy files আপডেট করা হয়েছে। Third-party game service-এর নিয়ম মেনে ব্যবহার করুন।
