<script>
    let gamemode = $state("")
</script>

<h1 class="title">Blooket Gamemodes Luck Simulator</h1>
<p>Choose a gamemode:</p>

<div class="gamemodes">
    <button onclick={() => gamemode = "cyber"}>
        <img src="/images/cyber.png" alt="Cyber Hack">
    </button>
    <button onclick={() => gamemode = "fishing"}>
        <img src="/images/fishing.webp" alt="Fishing Frenzy">
    </button>
    <button onclick={() => gamemode = "gold"}>
        <img src="/images/gold.webp" alt="Gold Quest">
    </button>
</div>

<style lang="scss">
    $background-color: #18101c;
    $accent1-color: #d1700f;
    $accent2-color: #8a1cc9;
    $contrast-color: #f8f5fa;
    @font-face {
        font-family: 'IBMPlexSerif';
        src: url('/fonts/IBMPlexSerif-Regular.woff2') format('woff2');
        font-weight: 100 800;
        font-display: swap;
    }

    @font-face {
        font-family: 'IBMPlexMono';
        src: url('/fonts/IBMPlexMono-Regular.woff2') format('woff2');
        font-weight: 100 800;
        font-display: swap;
    }

    :global(body) {
        font-family: 'IBMPlexSerif', serif
    }

    .gamemodes {
        display: grid;
        grid-template-columns: repeat(3,1fr);
        gap: 20px;

        button {
            cursor: pointer;
            border: 1px solid black;
        }
    }

    .title {
        text-align: center;
        font-family: 'IBMPlexMono', sans-serif
    }

</style>