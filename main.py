<!DOCTYPE html>
<html>
<head>
    <title>The JAMS Book Club</title>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <link href="https://googleapis.com" rel="stylesheet">
    <style>
        body { background: #0b162c; color: #fff; font-family: 'Playpen Sans', cursive, sans-serif; margin: 0; padding: 25px 15px; text-align: center; }
        h1 { font-family: 'Noisy Ramen', 'Bagel Fat One', cursive, sans-serif; color: #dceaff; font-size: 44px; margin: 10px 0 5px 0; }
        .subtitle, h2, h3, .book-title, .month-name { font-family: 'Recoleta', 'Fraunces', Georgia, serif; }
        .subtitle { color: #b6c6f0; font-size: 19px; margin-bottom: 25px; }
        .user-bar { display: inline-flex; align-items: center; gap: 10px; background: #162a52; border: 2px solid #dceaff; padding: 8px 16px; border-radius: 999px; font-size: 14px; color: #dceaff; }
        .who-overlay { position: fixed; inset: 0; background: rgba(11, 22, 44, 0.96); display: flex; align-items: center; justify-content: center; z-index: 999; padding: 20px; }
        .who-modal { background: #162a52; border: 4px solid #dceaff; border-radius: 20px; padding: 26px 22px; max-width: 520px; width: 100%; box-shadow: 0 10px 35px rgba(0,0,0,0.7); }
        .who-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 14px; margin-top: 16px; }
        .who-card { background: #b6c6f0; color: #162a52; border: 3px solid #dceaff; border-radius: 14px; padding: 16px 10px; cursor: pointer; transition: transform 0.15s, background 0.15s; }
        .who-card:hover { transform: scale(1.05); background: #dceaff; }
        .who-card strong { font-family: 'Recoleta', 'Fraunces', serif; font-size: 21px; display: block; margin-bottom: 3px; }
        .emoji-tray { display: flex; justify-content: center; gap: 8px; flex-wrap: wrap; margin-top: 14px; padding-top: 14px; border-top: 1px dashed #b6c6f0; }
        .emoji-btn { font-size: 22px; padding: 6px 10px; background: #b6c6f0; border: 2px solid #dceaff; border-radius: 10px; cursor: pointer; transition: transform 0.1s; }
        .emoji-btn:hover { transform: scale(1.15); background: #dceaff; }
        .card { background: #162a52; color: #fff; border-radius: 15px; padding: 20px; margin: 15px auto; max-width: 650px; border: 2px solid #b6c6f0; box-shadow: 0 6px 20px rgba(0,0,0,0.55); }
        .currently-reading { border: 4px solid #dceaff; }
        h2 { color: #dceaff; margin-top: 0; font-size: 26px; }
        .members { display: flex; justify-content: center; gap: 15px; flex-wrap: wrap; }
        .member-box { background: #b6c6f0; color: #162a52; padding: 15px; border-radius: 12px; width: 125px; border: 2px solid #dceaff; }
        input, select, textarea, button { font-family: 'Playpen Sans', cursive, sans-serif; border-radius: 8px; font-size: 14px; }
        input, select, textarea { padding: 10px; border: 2px solid #dceaff; margin: 5px 0; background: #f4f8ff; color: #162a52; }
        .form-stack { display: flex; flex-direction: column; align-items: center; gap: 8px; margin-bottom: 15px; }
        .form-stack input, .form-stack textarea { width: 85%; }
        button { background: #dceaff; color: #162a52; font-weight: bold; padding: 10px 20px; border: 2px solid #162a52; cursor: pointer; }
        button:hover { background: #b6c6f0; }
        .book-entry { background: #b6c6f0; color: #162a52; margin: 15px auto; padding: 16px; border-radius: 12px; border: 2px solid #dceaff; text-align: left; }
        .book-header { display: flex; justify-content: space-between; align-items: center; border-bottom: 2px solid #162a52; padding-bottom: 8px; margin-bottom: 8px; }
        .book-top-row { display: flex; gap: 14px; align-items: flex-start; margin-bottom: 10px; }
        .book-cover { width: 75px; height: 112px; object-fit: cover; border-radius: 8px; border: 2px solid #162a52; background: #dceaff; flex-shrink: 0; }
        .book-title { font-size: 20px; font-weight: bold; }
        .pitch-box { background: #dceaff; color: #162a52; padding: 10px; border-radius: 8px; border: 1px solid #162a52; flex: 1; }
        .reviews-section { background: rgba(255,255,255,0.55); padding: 10px; border-radius: 8px; }
        .review-item { padding: 6px 0; border-bottom: 1px dashed #162a52; font-size: 14px; }
        .review-item:last-child { border-bottom: none; }
        .add-review-row { display: flex; gap: 6px; margin-top: 10px; flex-wrap: wrap; }
        .add-review-row input { flex: 1; min-width: 140px; padding: 6px; border-color: #162a52; }
        .add-review-row select { padding: 6px; border-color: #162a52; }
        .add-review-row button { padding: 6px 12px; }
        .calendar-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 12px; margin-top: 15px; }
        .month-box { background: #b6c6f0; color: #162a52; padding: 12px; border-radius: 10px; border: 2px solid #dceaff; cursor: pointer; transition: transform 0.1s; }
        .month-box:hover { transform: scale(1.04); background: #dceaff; }
        .month-name { background: #dceaff; display: inline-block; padding: 3px 10px; border-radius: 6px; font-weight: bold; margin-bottom: 6px; border: 1px solid #162a52; }
        .botm-reveal { display: none; background: #dceaff; color: #162a52; border: 3px solid #b6c6f0; border-radius: 12px; padding: 16px; margin-top: 16px; }
        .meetup-bar { background: rgba(182,198,240,0.15); border: 1px solid #b6c6f0; border-radius: 10px; padding: 12px; margin-top: 14px; }
    </style>
</head>

<body>
    <div id="whoOverlay" class="who-overlay" style="display:none;">
        <div class="who-modal">
            <h2 style="font-size:30px; margin-bottom:4px;">👋 Who are you?</h2>
            <p style="color:#b6c6f0; margin-top:0; font-size:14px;">Click your name to enter The JAMS Book Club</p>
            <div class="who-grid" id="whoGrid"></div>
            <div id="emojiPickerSection" style="display:none;">
                <p style="color:#dceaff; font-size:14px; margin-bottom:6px;">✨ Pick <strong id="pickingForName">your</strong> mini profile emoji:</p>
                <div class="emoji-tray" id="emojiTray"></div>
            </div>
        </div>
    </div>

    <div class="user-bar">
        <span id="activeUserLabel">👤 Not signed in</span>
        <button onclick="openUserPicker()" style="padding:4px 12px; font-size:12px;">Switch / Emoji</button>
    </div>

    <h1>📚 The JAMS Book Club</h1>
    <p class="subtitle">Official headquarters for our favorite reads & reviews</p>

    <div class="card currently-reading">
        <h2>📖 Currently Reading</h2>
        <div id="currentBookDisplay"></div>
        <div style="margin-top: 10px;">
            <input type="text" id="currentBookInput" placeholder="Update current book title..." style="width: 55%; padding: 7px;">
            <button onclick="updateCurrentBook()" style="padding: 7px 14px;">Set Book</button>
        </div>
        <div class="meetup-bar">
            <p id="meetupDisplay" style="margin: 0 0 8px 0;"></p>
            <input type="text" id="meetupWhenInput" placeholder="New meetup day/time..." style="width: 38%; padding: 6px;">
            <input type="text" id="meetupGoalInput" placeholder="New reading goal..." style="width: 38%; padding: 6px;">
            <button onclick="updateMeetup()" style="padding: 6px 12px;">Save Meetup</button>
        </div>
    </div>

    <div class="card">
        <h2>✨ Club Members</h2>
        <div class="members" id="membersList"></div>
    </div>

    <div class="card">
        <h2>💡 Book Suggestions & Squad Reviews</h2>
        <div class="form-stack">
            <input type="text" id="bookTitle" placeholder="Book title...">
            <textarea id="bookWhy" rows="2" placeholder="Why is this book good? (The pitch!)"></textarea>
            <button id="addBookBtn" onclick="addBook()">Add Book Suggestion</button>
        </div>
        <div id="bookList"></div>
    </div>

    <div class="card">
        <h2>📅 Yearly Genre Calendar</h2>
        <p style="font-size: 14px; margin-top: -8px;"><em>Click any month to reveal or set its Book of the Month!</em></p>
        <div class="calendar-grid" id="calendarGrid"></div>
        <div id="botmReveal" class="botm-reveal"></div>
    </div>

    <script>
        const API_BASE = ["https://", "jams-book-club-production.up.railway.app"].join("");
        const OL_API = ["https://", "openlibrary.org", "/search.json?title="].join("");
        const OL_COV = ["https://", "covers.openlibrary.org", "/b/id/"].join("");
        const SQUAD_ROLES = { Arina: "Club Founder", Saanvi: "Book Scout", Manal: "Book Suggester", Jhanvi: "Book Researcher" };
        const EMOJI_CHOICES = ["👑", "🐉", "🦋", "🌙", "🍓", "🔮", "📚", "✨", "🦊", "🌊", "🎧", "🧸"];
        let currentUser = localStorage.getItem("jamsUser") || "";
        let clubData = JSON.parse(localStorage.getItem("jamsCache")) || {
            current_book: { title: "Percy Jackson: The Lightning Thief", cover: "" },
            meetup: { when: "January 7th Lunch", goal: "Read up to Chapter 10" },
            avatars: { Arina: "👑", Saanvi: "🧭", Manal: "💡", Jhanvi: "🔍" },
            suggestions: [], monthly_picks: {}
        };
        let activeMonth = null;
        const monthsData = [
            { name: "January", genre: "Dystopian" }, { name: "February", genre: "Romcom" },
            { name: "March", genre: "Mythology and folklore" }, { name: "April", genre: "Romantasy" },
            { name: "May", genre: "Dark Academia" }, { name: "June", genre: "Road trips and travel" },
            { name: "July", genre: "Thriller" }, { name: "August", genre: "Boarding School Fantasy" },
            { name: "September", genre: "Locked room mystery" }, { name: "October", genre: "Murder Mystery" },
            { name: "November", genre: "Survival Fiction" }, { name: "December", genre: "Time loop / Time travel" }
        ];
        function getAvatar(name) { return (clubData.avatars && clubData.avatars[name]) || "📖"; }
        function renderWhoModal() {
            let grid = document.getElementById("whoGrid"); grid.innerHTML = "";
            Object.keys(SQUAD_ROLES).forEach(name => {
                let c = document.createElement("div"); c.className = "who-card";
                c.onclick = () => selectUser(name);
                c.innerHTML = '<strong>' + getAvatar(name) + ' ' + name + '</strong><small>' + SQUAD_ROLES[name] + '</small>';
                grid.appendChild(c);
            });
            let tray = document.getElementById("emojiTray"); tray.innerHTML = "";
            EMOJI_CHOICES.forEach(em => {
                let b = document.createElement("button"); b.className = "emoji-btn"; b.textContent = em;
                b.onclick = () => pickEmoji(em);
                tray.appendChild(b);
            });
            if (currentUser) {
                document.getElementById("emojiPickerSection").style.display = "block";
                document.getElementById("pickingForName").textContent = currentUser + "'s";
            }
        }
        function checkUser() {
            renderWhoModal();
            if (!currentUser) { document.getElementById("whoOverlay").style.display = "flex"; }
            else { document.getElementById("whoOverlay").style.display = "none"; document.getElementById("activeUserLabel").textContent = getAvatar(currentUser) + " " + currentUser; }
        }
        function selectUser(name) { currentUser = name; localStorage.setItem("jamsUser", name); checkUser(); renderAll(); }
        function openUserPicker() { renderWhoModal(); document.getElementById("whoOverlay").style.display = "flex"; }
        async function pickEmoji(em) {
            if (!currentUser) return;
            if (!clubData.avatars) clubData.avatars = {};
            clubData.avatars[currentUser] = em;
            checkUser(); renderAll();
            await postToBackend("/set-avatar", { member: currentUser, emoji: em });
        }
        async function fetchCoverFast(t) {
            try {
                const c = new AbortController(); setTimeout(() => c.abort(), 2500);
                let r = await fetch(OL_API + encodeURIComponent(t) + "&limit=1", { signal: c.signal });
                let d = await r.json();
                if (d.docs && d.docs[0] && d.docs[0].cover_i) return OL_COV + d.docs[0].cover_i + "-M.jpg";
            } catch (e) {}
            return "";
        }
        function renderAll() {
            localStorage.setItem("jamsCache", JSON.stringify(clubData));
            if (currentUser) document.getElementById("activeUserLabel").textContent = getAvatar(currentUser) + " " + currentUser;
            let memBox = document.getElementById("membersList"); memBox.innerHTML = "";
            Object.keys(SQUAD_ROLES).forEach(name => {
                let mb = document.createElement("div"); mb.className = "member-box";
                mb.innerHTML = '<div style="font-size:26px;margin-bottom:4px;">' + getAvatar(name) + '</div><strong>' + name + '</strong><br><small>' + SQUAD_ROLES[name] + '</small>';
                memBox.appendChild(mb);
            });
            let cb = clubData.current_book || { title: "None yet", cover: "" };
            document.getElementById("currentBookDisplay").innerHTML = (cb.cover ? '<img src="' + cb.cover + '" class="book-cover" style="margin-bottom:8px;"><br>' : '') + '<h3 style="margin:4px 0;">"' + cb.title + '"</h3>';
            let m = clubData.meetup || { when: "January 7th Lunch", goal: "Read up to Chapter 10" };
            document.getElementById("meetupDisplay").innerHTML = '<strong>Next Meetup:</strong> ' + m.when + ' | <strong>Goal:</strong> ' + m.goal;
            let grid = document.getElementById("calendarGrid"); grid.innerHTML = "";
            monthsData.forEach(x => {
                let b = document.createElement("div"); b.className = "month-box";
                b.onclick = () => revealMonth(x.name, x.genre);
                b.innerHTML = '<div class="month-name">' + x.name + '</div><br>' + x.genre;
                grid.appendChild(b);
            });
            let list = document.getElementById("bookList"); list.innerHTML = "";
            (clubData.suggestions || []).forEach((book, i) => {
                let revs = (book.reviews && book.reviews.length) ? book.reviews.map(r => '<div class="review-item"><strong>' + getAvatar(r.member) + ' ' + r.member + '</strong> (' + r.rating + '): ' + r.text + '</div>').join("") : '<div class="review-item"><em>No reviews yet—be the first!</em></div>';
                let cov = book.cover ? '<img src="' + book.cover + '" class="book-cover">' : '';
                let byTag = book.suggested_by ? ' <small style="font-weight:normal;">(by ' + getAvatar(book.suggested_by) + ' ' + book.suggested_by + ')</small>' : '';
                let card = document.createElement("div"); card.className = "book-entry";
                card.innerHTML = [
                    '<div class="book-header"><span class="book-title">📖 ' + book.title + byTag + '</span>',
                    '<button onclick="deleteBook(' + i + ')" style="padding:4px 10px;font-size:13px;">❌ Delete</button></div>',
                    '<div class="book-top-row">' + cov + '<div class="pitch-box"><strong>✨ Why it\'s good:</strong> ' + book.why + '</div></div>',
                    '<div class="reviews-section"><strong>💬 Squad Reviews:</strong>' + revs,
                    '<div class="add-review-row"><select id="rating-' + i + '"><option value="⭐⭐⭐⭐⭐">⭐⭐⭐⭐⭐</option><option value="⭐⭐⭐⭐">⭐⭐⭐⭐</option><option value="⭐⭐⭐">⭐⭐⭐</option><option value="⭐⭐">⭐⭐</option><option value="⭐">⭐</option></select>',
                    '<input type="text" id="reviewText-' + i + '" placeholder="Review as ' + (currentUser || 'Member') + '..."><button onclick="addReview(' + i + ')">Post</button></div></div>'
                ].join("");
                list.appendChild(card);
            });
            if (activeMonth) revealMonth(activeMonth.name, activeMonth.genre);
        }
        async function loadClubData() {
            checkUser(); renderAll();
            try {
                let res = await fetch(API_BASE + "/data");
                clubData = await res.json();
                if (clubData.current_book && !clubData.current_book.cover) clubData.current_book.cover = await fetchCoverFast(clubData.current_book.title);
                let sug = clubData.suggestions || [];
                for (let j = 0; j < sug.length; j++) { if (!sug[j].cover) sug[j].cover = await fetchCoverFast(sug[j].title); }
                renderAll();
            } catch (e) {}
        }
        async function postToBackend(ep, pl) {
            try {
                let res = await fetch(API_BASE + ep, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(pl) });
                clubData = await res.json(); renderAll();
            } catch (e) { alert("Server waking up—click once more!"); }
        }
        async function updateCurrentBook() {
            let inp = document.getElementById("currentBookInput");
            if (inp.value.trim()) { let t = inp.value.trim(); inp.value = "Saving..."; await postToBackend("/set-current", { title: t, cover: await fetchCoverFast(t) }); inp.value = ""; }
        }
        async function updateMeetup() {
            let w = document.getElementById("meetupWhenInput"), g = document.getElementById("meetupGoalInput");
            let cur = clubData.meetup || { when: "January 7th Lunch", goal: "Read up to Chapter 10" };
            let nw = w.value.trim() || cur.when, ng = g.value.trim() || cur.goal;
            w.value = "Saving..."; await postToBackend("/set-meetup", { when: nw, goal: ng }); w.value = ""; g.value = "";
        }
        function revealMonth(m, g) {
            activeMonth = { name: m, genre: g };
            let box = document.getElementById("botmReveal"), s = (clubData.monthly_picks || {})[m];
            let pt = s ? s.title : "Not picked yet!", pc = (s && s.cover) ? '<img src="' + s.cover + '" class="book-cover" style="margin:8px auto;display:block;">' : '';
            box.style.display = "block";
                        box.innerHTML = '<h3 style="margin-top:0;">🌟 ' + m + ' (' + g + ') — Book of the Month</h3>' + pc + '<p style="font-size:18px;"><strong>📖 ' + pt + '</strong></p><input type="text" id="botmInput" placeholder="Type ' + m + '\'s book title..." style="width:60%;border-color:#162a52;"><button onclick="saveMonthlyBook(\'' + m + '\')">Save Pick</button>';
        }
        async function saveMonthlyBook(m) {
            let inp = document.getElementById("botmInput");
            if (inp.value.trim()) { let t = inp.value.trim(); inp.value = "Saving..."; await postToBackend("/set-month", { month: m, title: t, cover: await fetchCoverFast(t) }); }
        }
        async function addBook() {
            let t = document.getElementById("bookTitle"), w = document.getElementById("bookWhy"), b = document.getElementById("addBookBtn");
            if (t.value.trim()) { b.textContent = "Saving..."; let title = t.value.trim(); await postToBackend("/add-book", { title: title, suggested_by: currentUser || "The Squad", cover: await fetchCoverFast(title), why: w.value.trim() || "Recommended by the squad!" }); t.value = ""; w.value = ""; b.textContent = "Add Book Suggestion"; }
        }
        async function addReview(i) {
            let tx = document.getElementById("reviewText-" + i);
            if (tx.value.trim()) { let text = tx.value.trim(); tx.value = "Posting..."; await postToBackend("/add-review", { index: i, member: currentUser || "Member", rating: document.getElementById("rating-" + i).value, text: text }); }
        }
        async function deleteBook(i) { await postToBackend("/delete-book", { index: i }); }
        loadClubData();
    </script>
</body>
</html>
