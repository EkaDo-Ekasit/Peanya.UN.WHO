# help_autism.py
# Accessible explainer for complex topics. Educational use only.
SYSTEM_RULES = ["Use short, direct sentences.", "Explain metaphors before using them.", "Separate evidence from uncertainty.", "End with a short summary."]
KNOWLEDGE = {
 "shlp2": {"title":"SHLP2 and mitochondria","facts":["Mitochondria are organelles found in most human cells.","Mitochondria have a major role in ATP production.","Reactive oxygen species (ROS) can be produced during energy metabolism.","ROS also have normal signaling roles; excessive levels can contribute to cellular damage.","SHLP2 is a mitochondrial-derived peptide under investigation."],"true":["Some research examines mitochondrial function in subsets of autistic people.","Evidence is insufficient to use SHLP2 to diagnose or treat autism."],"not_true":["Mitochondria are not the sole cause of autism.","Not every autistic person has the same mitochondrial profile.","SHLP2 is not an established autism treatment."],"summary":"Mitochondria help produce energy. SHLP2 is being studied and is not an established diagnostic or treatment tool."},
 "electron": {"title":"Electrons and nerve signals","facts":["An electron has a negative electric charge.","Atoms can become ions by losing or gaining electrons.","Neurons use ion movement across cell membranes to generate electrical signals.","Ion pumps use ATP to maintain ion gradients."],"true":["Nerve signals are electrochemical signals involving ions.","Electric current in metal wires involves movement of electric charge."],"not_true":["Nerve signals are not simply electrons traveling along nerves like current in a wire.","Nerve signaling and household electricity work through different mechanisms."],"summary":"Nerve signals depend on ion movement across cell membranes, not electrons flowing down nerves like wires."}
}
def explain(topic_key, detailed=False):
    data=KNOWLEDGE.get(topic_key)
    if data is None:
        print("Topic not found. Available:", ", ".join(KNOWLEDGE)); return
    print("\n"+data["title"])
    for heading,key in [("Facts","facts"),("Supported statements","true"),("Do not conclude","not_true")]:
        print("\n"+heading)
        for i,item in enumerate(data[key],1): print(f"{i}. {item}")
    print("\nSummary:",data["summary"])
    if detailed: print("Educational information only; not medical advice.")
def add_topic(key,title,facts,true_list,not_true_list,summary):
    if not key or key in KNOWLEDGE: raise ValueError("A new, unique topic key is required.")
    KNOWLEDGE[key]={"title":title,"facts":list(facts),"true":list(true_list),"not_true":list(not_true_list),"summary":summary}
if __name__=="__main__":
    print("Accessible explainer. Topics: shlp2, electron. Type exit to quit.")
    while True:
        topic=input("\nTopic: ").strip().lower()
        if topic=="exit": break
        explain(topic)
