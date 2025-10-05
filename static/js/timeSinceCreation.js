export default function timeSinceCreation(date) {
    const now = new Date();
    const created = new Date(date);
    const diff = now - created;
    const days = Math.floor(diff / (1000 * 60 * 60 * 24));

    if (days < 1) return "Less than a day";
    else if (days < 30) return `${days} ${days === 1 ? "day" : "days"}` + ' ago';
    else if (days < 365) {
        const months = Math.floor(days / 30);
        return `${months} ${months === 1 ? "month" : "months"}` + ' ago';
    } else {
        const years = Math.floor(days / 365);
        return `${years} ${years === 1 ? "year" : "years"}` + ' ago';
    }
}