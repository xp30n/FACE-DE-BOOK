// send the user to the scammed page once they scroll to the bottom of the feed
window.addEventListener("scroll", function () {
  const reachedBottom =
    window.innerHeight + window.scrollY >= document.body.scrollHeight - 2;

  if (reachedBottom) {
    window.location.href = "/scammed";
  }
});
