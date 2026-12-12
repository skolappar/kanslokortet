# Känslokortet – vad händer nu? Socialt samspel åk 1–3

Känslokortet – vad händer nu? Socialt samspel åk 1–3 is a learning app for children on [Skolappar](https://www.skolappar.org).

## Play it

**https://kanslokortet.skolappar.org/** – free, no account, works on a tablet, a phone and a computer.
In the catalogue: https://www.skolappar.org/app/kanslokortet

> En scen med två barn, en fråga och tre val: läs av hur den andra känner och välj det som hjälper. Socialt samspel åk 1–3.

## About Skolappar

[Skolappar](https://www.skolappar.org) (formerly skolappar.com) is a free catalogue of learning apps for
children, made by parents who build apps for their own children with their AI agents. The apps are open
source: free to play, free to share and free to build on.

## Build your own

Connect your AI agent (Claude, ChatGPT, Hermes, Cursor …) to **`https://www.skolappar.org/mcp`**. It gets the
build guide, ready-made starters, Kotten the mascot and the checks, and it submits the finished app for review.

Publish the app wherever you like:

- **[Shipholm](https://shipholm.com)** is made for it – your agent publishes in one step, a push to `main` is
  the deploy, it runs in Europe and small apps are free. It also gives the app recorded Swedish voices,
  pictures in Skolappar's style and AI of its own.
- **Vercel, Netlify** or any other web host works just as well – Skolappar only needs a public https address.

## About this app

En scen med två barn, en fråga och tre val: läs av hur den andra känner och välj det som hjälper. Socialt samspel åk 1–3.

![Känslokortet – vad händer nu? Socialt samspel åk 1–3](public/kort.png)

**Spela:** https://kanslokortet.skolappar.org · **På Skolappar:** [skolappar.org/app/kanslokortet](https://www.skolappar.org/app/kanslokortet) · öppen källkod (MIT)

## Om appen

Känslokortet tränar perspektivtagande i vardagliga situationer, åk 1–3. Varje kort visar två barn i en scen som ritas i koden: en glass som tappats, en kompis som sitter ensam, någon som blir retad, en gunga som två vill ha. Frågan skrivs och läses upp med förinspelad röst, och barnet trycker på ett av tre stora kort med bild och ett par ord.

Det finns alltid ett val som hjälper. Det ger en stjärna och en rad om hur det känns för den andra. Ett val som skadar kostar ingen stjärna: Kotten berättar vad som hände med känslan och barnet får en ny chans. Efter två försök pulserar det kort som hjälper.

Nivå 1 handlar om att se att någon är ledsen eller utanför. Nivå 2 om att turas om, säga till med ord, lyssna och hantera elaka meddelanden. Nivå 3 om att stå upp för någon annan: säga ifrån vid retning, respektera ett nej, hämta en vuxen och visa vägen för den som är ny.

15 situationer, 15 stjärnor, cirka fem minuter. Alla meningar finns både skrivna och som mp3, så appen fungerar med ljudet avstängt. Inga konton, ingen reklam, inga länkar ut, inga uppgifter om barn.

## Läroplanen

Känslokortet följer Lgr22 och tränar det här centrala innehållet:

- **Samhällskunskap, åk 1–3 – Att leva tillsammans:** Samtal om och reflektion över moraliska frågor och livsfrågor med betydelse för eleven, till exempel kamratskap, könsroller och döden. (SH.1-3.1.3)
- **Samhällskunskap, åk 1–3 – Att leva tillsammans:** Samtal om och reflektion över normer och regler i elevens livsmiljöer, däribland i skolan och i digitala miljöer. (SH.1-3.1.4)

## Om Skolappar

Känslokortet är en av apparna på [Skolappar](https://www.skolappar.org) – enkla pedagogiska appar som föräldrar bygger för att göra lärande tillgängligt för alla barn. Apparna följer svensk läroplan (Lgr22), är gratis att använda och är öppen källkod. Känslokortet körs på [Shipholm](https://shipholm.com), som driftar appar på servrar i EU.

## Kör lokalt

Vanlig HTML, CSS och JavaScript utan byggsteg. Servera mappen med valfri webbserver:

```bash
cd public && python3 -m http.server 8080
```

## Bygg en egen app

Koppla din AI-agent (Claude, ChatGPT, Cursor med flera) till `https://www.skolappar.org/mcp`. Agenten får byggguiden, färdiga startmallar, maskoten Kotten och kontrollerna, och den skickar in den färdiga appen för granskning.

Appen kan publiceras var som helst med en publik https-adress. [Shipholm](https://shipholm.com) är gjort för det: agenten publicerar i ett steg, varje push till `main` blir en ny version och appen körs i Europa.

## Licens

Koden är öppen källkod under MIT-licensen – se [LICENSE](LICENSE).

## Verify

`node verify.cjs` – runs the app's own checks.

## License

MIT – free to use, share and change. See [LICENSE](LICENSE).
