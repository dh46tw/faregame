// 首屏表頭示意：時鐘走動、里程累加、車資依台中日間費率跳表
(() => {
  const RATE = { baseKm: 1.25, baseFare: 85, stepKm: 0.2, stepFare: 5 };
  const KM_PER_TICK = 0.04;
  const START_KM = 1.62;
  const RESET_FARE = 300;

  const el = (name) => document.querySelector(`[data-meter="${name}"]`);
  const clockEl = el("clock");
  const fareEl = el("fare");
  const kmEl = el("km");
  if (!clockEl || !fareEl || !kmEl) return;

  const pad = (n) => String(n).padStart(2, "0");

  const fareFor = (km) => {
    if (km <= RATE.baseKm) return RATE.baseFare;
    return RATE.baseFare + Math.ceil((km - RATE.baseKm) / RATE.stepKm) * RATE.stepFare;
  };

  const renderClock = () => {
    const now = new Date();
    clockEl.textContent = `${pad(now.getHours())}:${pad(now.getMinutes())}:${pad(now.getSeconds())}`;
  };

  let km = START_KM;
  const renderTrip = () => {
    const fare = fareFor(km);
    kmEl.textContent = km.toFixed(2);
    fareEl.textContent = String(fare);
    // 跑到一定金額就重新開始，避免數字超出殘影位數
    km = fare >= RESET_FARE ? START_KM : km + KM_PER_TICK;
  };

  const animate = !window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  renderClock();
  renderTrip();
  setInterval(() => {
    renderClock();
    if (animate) renderTrip();
  }, 1000);
})();
