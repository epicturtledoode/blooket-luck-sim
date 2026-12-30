<script lang="ts">
    let gamemode = $state<string>("");
    let gamelength = $state<number>(7);
    let trials = $state<number>(15);

    let skill1 = $state<number>(100);
    let skill2 = $state<number>(50);
    let skill3 = $state<number>(50);
    let luck1 = $state<number>(50);
    let luck2 = $state<number>(100);
    let luck3 = $state<number>(50);
</script>

<div class="navbar">
    <div>
        <h3 class="title">Blooket Gamemodes Luck Simulator</h3>
        <p class="subtitle">Human spaghetti code by epicturtledude</p>
    </div>
    <div class="tabs">
        <button class="active">Config</button>
        <button>Graph</button>
        <button>About</button>
    </div>
</div>

<div class="mainpanel">
    <div class="panel">
        <div class="minipanel">
            <p class="heading">Choose a gamemode:</p>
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
        </div>
        <div class="minipanel">
            <p>Game length (minutes): {gamelength}</p>
            <input type="range" min="5" max="10" bind:value={gamelength}>
        </div>
        <div class="minipanel">
            <p># of trials: {trials}</p>
            <input type="range" min="5" max="25" bind:value={trials}>
        </div>
    </div>

    <div class="panel">
        <p class="heading">Define luck and skill levels</p>
        <div class="playerconfigs">
            <div class="playerconfig">
                <h2>Player 1</h2>
                <p>Skill Score: {skill1}</p>
                <input type="range" min="0" max="100" bind:value={skill1}>
                <p>Luck Score: {luck1}</p>
                <input type="range" min="0" max="100" bind:value={luck1}>
                <p>Answer time range: </p>
            </div>
            <div class="playerconfig">
                <h2>Player 2</h2>
                <p>Skill Score: {skill2}</p>
                <input type="range" min="0" max="100" bind:value={skill2}>
                <p>Luck Score: {luck2}</p>
                <input type="range" min="0" max="100" bind:value={luck2}>
            </div>
            <div class="playerconfig">
                <h2>Player 3</h2>
                <p>Skill Score: {skill3}</p>
                <input type="range" min="0" max="100" bind:value={skill3}>
                <p>Luck Score: {luck3}</p>
                <input type="range" min="0" max="100" bind:value={luck3}>
            </div>
        </div>
    </div>
    <div class="panel">
        <p>Variable Explainations</p>
    </div>
</div>

<style lang="scss">
    $bg-color: #18101c;
    $accent1-color: #d1700f;
    $accent2-color: #8a1cc9;
    $text-color: #f8f5fa;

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
        font-family: 'IBMPlexSerif', serif;
        background-color: $bg-color;
        color: $text-color;
    }

    h2 {
        font-family: 'IBMPlexMono', sans-serif;
    }

// Header //////////////////////////////////////

    .navbar {
        display: flex;
        align-items: center;
        gap: 7px;
        padding: 0 0.5rem;

        .title {
            font-family: 'IBMPlexMono', sans-serif;
            border-bottom: 1px solid $accent1-color;
            margin-bottom: 0px;
        }

        .subtitle {
            font-family: 'IBMPlexMono', sans-serif;
            font-style: italic;
            color: rgba($text-color,0.5);
            margin-top: 5px;
        }
        
        .tabs {
            margin-left: auto;
        }

        button {
            outline: 2px solid $accent2-color;
            border: 2px solid transparent;
            background: transparent;
            padding: 0.25rem 1.25em;
            transform: skewX(-20deg);
            color: $text-color;
            font-family: 'IBMPlexMono', sans-serif;
            cursor: pointer;

            &.active {
                color: $text-color;
                border: 2px solid $bg-color;
                background-color: $accent1-color;
                outline: 2px solid $text-color;
            }

            &:hover {
                border: 2px solid $bg-color;
                background-color: $accent2-color;
            }
        }
    }

// Terminal //////////////////////////////////////
    
    .mainpanel {
        display: flex;
        border: 1px solid $text-color;
        margin: 0 0.5rem;
        padding: 0.25rem;
        gap: 0.25rem;

        .panel {
            border: 1px solid $accent1-color;
            background-color: $bg-color;
            padding: 0.5rem;
            padding-top: 0%;

            .heading {
                background-color: $accent1-color;
                padding: 0 0.5rem;
                font-family: 'IBMPlexMono', sans-serif;
            }
        }

        .minipanel {
            padding-bottom: 0.5rem;
            border-bottom: 1px dashed $accent1-color;

        }
    }

// Gamemodes //////////////////////////////////////
    .gamemodes {
        display: flex;
        align-items: center;
        gap: 5px;

        button {
            cursor: pointer;
            background-color: transparent;
            border: 1px solid $accent2-color;
            opacity: 60%;
            display: flex;
            align-items: center;
            padding: 0.25rem 0;

            &:hover {
                opacity: 100%;
                border: 1px solid $accent1-color;
                outline: 1px solid $accent1-color;
            }

            img {
                max-width: 100%;
            }
        }
    }

// Player Configs //////////////////////////////////////

    .playerconfigs {
        display: flex;
        gap: 10px;
        
        .playerconfig {
            grid-row: span;
            border: 1px solid $accent1-color;
            padding: 1vh;
        }
    }
</style>