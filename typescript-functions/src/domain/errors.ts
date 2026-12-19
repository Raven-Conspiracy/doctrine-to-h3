/** Domain errors for synthetic doctrine-to-H3 indexing. */
export class DoctrineH3Error extends Error {
  constructor(message: string) {
    super(message);
    this.name = "DoctrineH3Error";
  }
}
