/* Confirmaciones de Recipe Assistant. No sustituye al aviso beforeunload del navegador. */
export function confirmAssistant(message, {title="Confirmar acción", accept="Confirmar"}={}) {
  const dialog=document.getElementById("assistant-confirm-dialog");
  if(!(dialog instanceof HTMLDialogElement) || dialog.open)
    return Promise.resolve(false);
  const heading=document.getElementById("assistant-confirm-title");
  const text=document.getElementById("assistant-confirm-message");
  const acceptButton=document.getElementById("assistant-confirm-accept");
  const cancelButton=document.getElementById("assistant-confirm-cancel");
  const previous=document.activeElement;
  heading.textContent=title;
  text.textContent=message;
  acceptButton.textContent=accept;
  return new Promise(resolve=>{
    function finish(){
      dialog.removeEventListener("close",finish);
      const confirmed=dialog.returnValue==="confirm";
      if(previous instanceof HTMLElement && previous.isConnected && !previous.matches(":disabled"))
        previous.focus();
      resolve(confirmed);
    }
    dialog.addEventListener("close",finish);
    dialog.returnValue="cancel";
    dialog.showModal();
    cancelButton.focus();
  });
}
