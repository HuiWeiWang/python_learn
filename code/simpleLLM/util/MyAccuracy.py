import torch


def compute_accuracy(model,dataloader):
    model = model.eval()
    correct = 0.0
    total_examples = 0

    for idx,(features,lables) in enumerate(dataloader):
        with torch.no_grad():
            logits = model(features)

        predictions = torch.argmax(logits,dim=1)
        compare = lables == predictions
        correct += torch.sum(compare)
        total_examples += len(compare)

    return (correct / total_examples).item()

